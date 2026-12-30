"""Developer pay and AI-tool answers by country, Stack Overflow Developer Survey 2024-2026.
Streams the official CSVs (3 years in parallel); no raw file is written to disk.
Optional: --local DIR reads DIR/r24.csv etc. (identical files) instead of downloading."""
import csv, os, sys, urllib.request, statistics, hashlib
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
csv.field_size_limit(10**8)
REVISION="9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7"
ROOT=f"https://media.githubusercontent.com/media/StackExchange/Survey/{REVISION}/packages/archive/"
# Git LFS object IDs from the exact source revision, including the local --local path.
DIGESTS={
    2024:"7f2c2dbf6989d00b80a7351de4bb3af4b52b21cc52d5c947891bbc4f4e5cbe49",
    2025:"2d1f65308877282edfb4470520eabbc08cb499118432a3dcec6a66c086aa2baa",
    2026:"ad520b4d5d71f240141e63f0d6f81a3b1898cbdc69efe9ea985496533b15fc2c",
}
ALIASES={"Republic of Korea":"South Korea", "Republic of Moldova":"Moldova"}

URL={2024:ROOT+"2024/results.csv",2025:ROOT+"2025/results.csv",2026:ROOT+"2026/survey_results_public.csv"}
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw")
NAME={"United States of America":"USA","United Kingdom of Great Britain and Northern Ireland":"GBR","Germany":"DEU","Singapore":"SGP","India":"IND",
 "Brazil":"BRA","Mexico":"MEX","Indonesia":"IDN","Viet Nam":"VNM","Pakistan":"PAK","Argentina":"ARG","Colombia":"COL","Peru":"PER","Turkey":"TUR",
 "Nigeria":"NGA","South Africa":"ZAF","Egypt":"EGY","Morocco":"MAR","Saudi Arabia":"SAU","Kenya":"KEN","Madagascar":"MDG","Nepal":"NPL","Ethiopia":"ETH"}
LO,HI=600,1_000_000        # USD/yr trim for unit errors, applied before the median
def prof(y,r):
    if y==2024: return r["MainBranch"]=="I am a developer by profession" and r["Employment"].startswith("Employed, full-time")
    if y==2025: return r["MainBranch"]=="I am a developer by profession" and r["Employment"]=="Employed"
    return r["CodeMain"]=="I create code as a primary part of my job" and r["Employment"]=="Employed"
def year(a):
    y,local=a
    source = (open(Path(local)/f"r{y%100}.csv","rb") if local else
              urllib.request.urlopen(urllib.request.Request(URL[y],headers={"User-Agent":"Mozilla/5.0"}),timeout=90))
    with source:
        digest=hashlib.sha256()
        def decoded():
            for i,line in enumerate(source):
                digest.update(line)
                yield line.decode("utf-8-sig" if not i else "utf-8",errors="replace")
        result=tabulate(y,decoded())
        if digest.hexdigest()!=DIGESTS[y]:
            raise ValueError(f"{y}: incomplete or changed Stack Overflow survey (SHA-256 mismatch)")
        return result

def tabulate(y,f):
    pay={}; ai={}; allc={}
    def add(c,m,hit):
        x=ai.setdefault((c,m),[0,0]); x[1]+=1; x[0]+=bool(hit)
    for r in csv.DictReader(f):
        n0=ALIASES.get(r["Country"], r["Country"])
        c=NAME.get(n0); p=prof(y,r)
        if n0 in ("","NA"): continue
        a=allc.setdefault(n0,[[],0,0,0,0])           # pay, vendor-n, any Chinese vendor, switch-n, switched for cost
        if p:
            try: v=float(r["ConvertedCompYearly"])
            except ValueError: v=0
            if LO<=v<=HI: a[0].append(v)
        if y==2026:
            l=r["LLMHaveWorkedWith"]; t=r["AIToolSwitch"]
            if l not in ("NA",""): a[1]+=1; a[2]+=bool(set(l.split(";"))&{"DeepSeek","Alibaba Qwen","Moonshot AI","Zhipu AI","01.AI"})
            if t not in ("NA","") and not t.startswith("Not applicable"): a[3]+=1; a[4]+=("lower cost" in t or "too expensive" in t)
        if c is None: continue
        if p:
            try: v=float(r["ConvertedCompYearly"])
            except ValueError: v=None
            if v is not None and LO<=v<=HI: pay.setdefault(c,[]).append(v)
            s=r["AISelect"]
            if s not in ("NA",""):
                if y==2026: add(c,"uses_ai_tools_at_work",not s.startswith("I don"))
                else: add(c,"uses_ai_tools",s.startswith("Yes"))
                if y==2025: add(c,"uses_ai_tools_daily",s=="Yes, I use AI tools daily")
        if y==2026:
            l=r["LLMHaveWorkedWith"]
            if l not in ("NA",""):
                v=set(l.split(";"))
                add(c,"llm_vendor_any_chinese",v&{"DeepSeek","Alibaba Qwen","Moonshot AI","Zhipu AI","01.AI"})
                add(c,"llm_vendor_deepseek","DeepSeek" in v); add(c,"llm_vendor_anthropic","Anthropic" in v); add(c,"llm_vendor_openai","OpenAI" in v)
            t=r["AIToolSwitch"]
            if t not in ("NA","") and not t.startswith("Not applicable"):
                add(c,"switched_tool_mainly_for_cost","lower cost" in t or "too expensive" in t)
                add(c,"switched_tool_any_reason",t.startswith("Yes"))
    return y,pay,ai,allc
def q(v,p):
    v=sorted(v); k=(len(v)-1)*p; i=int(k); return v[i]+(v[min(i+1,len(v)-1)]-v[i])*(k-i)
if __name__=="__main__":
    local=sys.argv[sys.argv.index("--local")+1] if "--local" in sys.argv else None
    with ProcessPoolExecutor(3) as ex: res=list(ex.map(year,[(y,local) for y in (2024,2025,2026)]))
    allpay={}
    with open(os.path.join(OUT,"dev_wages.csv"),"w",newline="",encoding="utf-8") as f, open(os.path.join(OUT,"dev_ai_use.csv"),"w",newline="",encoding="utf-8") as g:
        w=csv.writer(f); w.writerow("iso3,source,year,population_definition,n,stat,value,currency,period,gross_or_net,nominal_or_ppp,quality_flag,source_id".split(","))
        z=csv.writer(g); z.writerow("iso3,year,metric,n,value_pct,denominator,source_id".split(","))
        def emit(c,y,v,sid):
            fl="n<10" if len(v)<10 else "n<30" if len(v)<30 else "ok"
            for s,val in (("median",statistics.median(v)),("p25",q(v,.25)),("p75",q(v,.75))):
                w.writerow([c,"Stack Overflow Developer Survey",y,"professional developers, employed (2024: full-time); USD 600-1,000,000/yr",len(v),s,round(val),"USD","year","gross","nominal",fl,sid])
        for y,pay,ai,_ in res:
            for c,v in sorted(pay.items()): emit(c,y,v,"devpay_so%d"%y); allpay.setdefault(c,[]).extend(v)
            for (c,m),(h,n) in sorted(ai.items()):
                z.writerow([c,y,m,n,round(100*h/n,2),"respondents in country answering this question"+("" if y==2026 and not m.startswith("uses") else "; professional developers only"),"devpay_so%d"%y])
        for c,v in sorted(allpay.items()): emit(c,"2024-2026",v,"devpay_so2026")
    names=sorted({n for r in res for n in r[3]})
    with open(os.path.join(OUT,"dev_all_countries.csv"),"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["country_so","n_pay_2024_2026","median_pay_usd_year_gross","n_vendor_2026","any_chinese_vendor","n_switch_2026","switched_for_cost","source_id"])
        for n in names:
            v=[x for r in res for x in r[3].get(n,[[]])[0]]; z=res[2][3].get(n,[[],0,0,0,0])
            w.writerow([n,len(v),round(statistics.median(v)) if v else "NA"]+z[1:]+["devpay_so2026"])
    for c in NAME.values(): print(c,[(y,len(p.get(c,[])),round(statistics.median(p[c])) if p.get(c) else None) for y,p,_,_ in res],"pooled",len(allpay.get(c,[])),round(statistics.median(allpay[c])) if c in allpay else None)
