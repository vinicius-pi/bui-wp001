"""Recurring price snapshot for the BUI affordability index. Standard library only; no API keys.
Each run reads OpenAI's public checkout price configuration for every country in data/raw/openai_checkout_all.csv,
same-day exchange rates, and the public pricing pages listed in PAGES (URLs taken from data/sources.json), and writes:
  data/snapshots/checkout/<date>.csv        list price, currency and stated tax per country and plan
  data/snapshots/fx/<date>.csv              local currency per US dollar
  data/snapshots/affordability/<date>.csv   tax-inclusive US$ price as % of monthly GDP per head, and whether it exceeds 2%
  data/snapshots/index_2pct.csv             one row per date and plan: countries, countries above 2%, median % (complete full-panel runs only)
  data/snapshots/failures/<date>.csv        countries that failed after exponential-backoff retries (written only on partial failure)
  data/snapshots/pages.csv                  one row per date and page: HTTP status, bytes, SHA-256, changed or not
  data/snapshots/pages/<id>/<date>.txt.gz   visible text of the page, only when its hash differs from the last stored copy
A rerun on the same UTC date replaces that date's files and rows. Transient HTTP/network errors retry with exponential
backoff; partial-panel or subset runs are logged cleanly and refused from index_2pct.csv so the denominator never drifts.
GDP per head is the World Bank series in data/raw/wb_all.csv (NY.GDP.PCAP.CD, latest year).
  python scripts/snapshot_prices.py                      full run (about 3 minutes)
  python scripts/snapshot_prices.py --dry-run            three countries, no page bodies, writes nothing
  python scripts/snapshot_prices.py --countries BR,IN    a subset (does not upsert index_2pct.csv)"""
import argparse, csv, datetime, gzip, hashlib, html, json, os, re, statistics, sys, time, urllib.error, urllib.request
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW=os.path.join(ROOT,"data","raw")
CHECKOUT="https://chatgpt.com/backend-anon/checkout_pricing_config/configs/"
FX="https://open.er-api.com/v6/latest/USD"
PLANS={"go":"ChatGPT Go","plus":"ChatGPT Plus","prolite":"ChatGPT Pro 100","pro":"ChatGPT Pro 200","promax":"ChatGPT Pro 500"}
PAGES=("price_cg_pricing","price_oa_go","price_oa_go_india","price_oa_pro","price_claude_pricing","canonB_p_anthropic","canonB_p_openai","canonB_p_deepseek")
LINE=2.0                                                   # % of monthly GDP per head: an analogue of Broadband Commission Target 2 (2% of monthly GNI per capita)
UA={"User-Agent":"Mozilla/5.0 (BUI price snapshot; +https://github.com)"}
MAX_PAGE=3_000_000
RETRY_STATUS={429,500,502,503,504}

def get(url,timeout=60,retries=3,base_delay=1.0):
    for attempt in range(retries+1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=timeout) as r:
                return r.status,r.read(MAX_PAGE+1)
        except urllib.error.HTTPError as e:
            if e.code in RETRY_STATUS and attempt<retries:
                time.sleep(base_delay*(2**attempt)); continue
            raise
        except (urllib.error.URLError,TimeoutError,OSError):
            if attempt<retries:
                time.sleep(base_delay*(2**attempt)); continue
            raise

def rows(path):
    with open(path,encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def write_csv(path,head,data):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"w",encoding="utf-8",newline="") as f: w=csv.writer(f,lineterminator="\n"); w.writerow(head); w.writerows(data)
def upsert(path,head,new,key):
    """replace rows whose key equals a new row's key, keep the rest, sort by key"""
    old=[[r[h] for h in head] for r in rows(path)] if os.path.exists(path) else []
    ks={tuple(r[i] for i in key) for r in new}; out=[r for r in old if tuple(r[i] for i in key) not in ks]+[[str(x) for x in r] for r in new]
    write_csv(path,head,sorted(out,key=lambda r:tuple(r[i] for i in key)))
def visible_text(b):
    """page text without scripts, styles and tags; hashing this ignores per-request tokens in the HTML"""
    t=b.decode("utf-8","replace"); t=re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>"," ",t); t=re.sub(r"(?s)<[^>]+>"," ",t)
    return re.sub(r"[ \t\r\f\v]+"," ",re.sub(r"\s*\n\s*","\n",html.unescape(t))).strip().encode("utf-8")
def num(x):
    try: return float(x)
    except (TypeError,ValueError): return None

def main(a):
    today=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"); out=os.path.join(a.out,"data","snapshots")
    cc={r["iso2"]:r["iso3"] for r in rows(os.path.join(RAW,"openai_checkout_all.csv"))}
    want=[c.strip().upper() for c in a.countries.split(",") if c.strip()] if a.countries else sorted(cc)
    if a.dry_run and not a.countries: want=["BR","IN","US"]
    gdp={}
    for r in rows(os.path.join(RAW,"wb_all.csv")):
        if r["variable"]=="gdp_pc_usd" and num(r["value"]) and (r["iso3"] not in gdp or r["year"]>gdp[r["iso3"]][0]): gdp[r["iso3"]]=(r["year"],float(r["value"]))
    try:
        s,b=get(FX,retries=a.retries,base_delay=a.backoff); fx=json.loads(b); rates=fx["rates"]
    except Exception as e:
        print(f"{today}: FX fetch failed after {a.retries} retries: {type(e).__name__}: {e}"); return 2
    fx_rows=[[k,v,fx.get("time_last_update_utc","")] for k,v in sorted(rates.items())]
    chk,bad=[],[]
    for i,c in enumerate(want):
        try: s,b=get(CHECKOUT+c,retries=a.retries,base_delay=a.backoff); d=json.loads(b)
        except Exception as e: bad.append((c,getattr(e,"code",type(e).__name__))); continue
        cur=d.get("currency_config",d)
        for k,pl in PLANS.items():
            m=(cur.get(k) or {}).get("month") if isinstance(cur.get(k),dict) else None
            if m: chk.append([c,cc.get(c,""),pl,m.get("amount"),cur.get("symbol_code"),m.get("tax"),cur.get("tax_type"),cur.get("tax_percent")])
        if i<len(want)-1: time.sleep(a.pause)
    if want and len(bad)==len(want): print("every country failed:",bad[:5]); return 2
    aff=[]
    for c,i3,pl,amt,ccy,flag,ttype,tpct in chk:
        amt,rate=num(amt),num(rates.get(ccy))
        if amt is None or not rate: continue
        usd=amt/rate*(1 if flag=="inclusive" else 1+(num(tpct) or 0)/100)
        g=gdp.get(i3); pct=100*usd/(g[1]/12) if g else None
        aff.append([i3,pl,f"{usd:.4f}",flag,ttype,tpct if tpct is not None else "",g[0] if g else "NA",f"{pct:.4f}" if pct is not None else "NA","NA" if pct is None else int(pct>LINE)])
    idx=[]
    for pl in PLANS.values():
        v=[float(r[7]) for r in aff if r[1]==pl and r[7]!="NA"]
        if v: idx.append([today,pl,len(v),sum(x>LINE for x in v),f"{statistics.median(v):.4f}"])
    pages=[]
    if not a.no_pages and not a.dry_run:
        src={x["id"]:x["url"] for x in json.load(open(os.path.join(ROOT,"data","sources.json"),encoding="utf-8"))["sources"]}
        log=os.path.join(out,"pages.csv"); last={}
        if os.path.exists(log):
            for r in rows(log):
                if r["date"]<today and r["sha256"]: last[r["id"]]=r["sha256"]
        for pid in PAGES:
            u=src.get(pid)
            if not u: continue
            try: s,b=get(u,retries=a.retries,base_delay=a.backoff); b=visible_text(b[:MAX_PAGE]); h=hashlib.sha256(b).hexdigest()
            except Exception as e: pages.append([today,pid,u,getattr(e,"code",type(e).__name__),0,"",0]); continue
            ch=int(last.get(pid)!=h); pages.append([today,pid,u,s,len(b),h,ch])
            if ch:
                p=os.path.join(out,"pages",pid,today+".txt.gz"); os.makedirs(os.path.dirname(p),exist_ok=True)
                with open(p,"wb") as f: f.write(gzip.compress(b,mtime=0))
    partial=bool(bad) or bool(a.countries)
    print(f"{today}: {len(want)-len(bad)}/{len(want)} countries, {len(chk)} plan prices, {len(rates)} FX rates, {len(pages)} pages; failed: {bad or 'none'}")
    for r in idx: print(f"  {r[1]}: {r[3]} of {r[2]} countries above {LINE:g}% of monthly GDP per head (median {float(r[4]):.2f}%)")
    if a.dry_run: print("dry run: nothing written"); return 0
    write_csv(os.path.join(out,"checkout",today+".csv"),["iso2","iso3","plan","amount","currency","tax_flag","tax_type","tax_percent"],chk)
    write_csv(os.path.join(out,"fx",today+".csv"),["currency","lcu_per_usd","as_of_utc"],fx_rows)
    write_csv(os.path.join(out,"affordability",today+".csv"),["iso3","plan","usd_incl_tax","tax_flag","tax_type","tax_percent","gdp_pc_year","pct_of_monthly_gdp_pc","above_2pct"],aff)
    if bad:
        write_csv(os.path.join(out,"failures",today+".csv"),["date","iso2","iso3","error"],[[today,c,cc.get(c,""),err] for c,err in bad])
    if partial:
        print(f"SKIP index_2pct.csv upsert: incomplete/subset panel ({len(want)-len(bad)}/{len(want)} countries, subset={bool(a.countries)})")
    else:
        upsert(os.path.join(out,"index_2pct.csv"),["date","plan","countries","above_2pct","median_pct"],idx,(0,1))
    if pages: upsert(os.path.join(out,"pages.csv"),["date","id","url","status","bytes","sha256","changed"],pages,(0,1))
    return 0

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run",action="store_true"); ap.add_argument("--no-pages",action="store_true")
    ap.add_argument("--countries",default=""); ap.add_argument("--pause",type=float,default=0.6); ap.add_argument("--out",default=ROOT)
    ap.add_argument("--retries",type=int,default=3); ap.add_argument("--backoff",type=float,default=1.0)
    sys.exit(main(ap.parse_args()))
