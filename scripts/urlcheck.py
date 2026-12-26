"""Live check of every distinct URL in data/sources.json. ok = 2xx/3xx; refused = server answered 401/403/429 (page exists, blocks scripts); dead = 404/410; error = no answer."""
import json, csv, os, re, time, collections, urllib.request, urllib.error, threading
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
SEM=collections.defaultdict(lambda:threading.Semaphore(6))
def one(u):
    with SEM[urlsplit(u).netloc]:
        for t in range(2):
            try:
                r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0","Accept":"*/*","Range":"bytes=0-2047"}),timeout=20); r.read(512); return u,r.status,"ok"
            except urllib.error.HTTPError as e: 
                if e.code in (416,): return u,e.code,"ok"
                if e.code in (401,403,429): st="refused"
                elif e.code in (404,410): return u,e.code,"dead"
                else: st="error"
                res=(u,e.code,st)
            except Exception as e: res=(u,type(e).__name__,"error")
        return res
def run(ROOT):
    J=json.load(open(os.path.join(ROOT,"data","sources.json"),encoding="utf-8")); src={s["url"] for s in J["sources"]}
    more=set(x.rstrip(".,;:)") for x in re.findall(r"https?://[^\s\"\\<>]+",json.dumps(J,ensure_ascii=False)))-src     # URLs in the gaps log: often the ones that failed
    U=sorted(src|more)
    A=[u for u in U if "apps.apple.com" in u]; B=[u for u in U if "apps.apple.com" not in u]; r={}     # Apple rate-limits: gentler pool, in parallel with the rest
    with ThreadPoolExecutor(40) as e1, ThreadPoolExecutor(3) as e2:
        a,b=e1.map(one,B),e2.map(one,A); r={x[0]:x for x in [*a,*b]}
    again=[u for u in U if r[u][2]!="ok" and r[u][1]!=403]
    if again: time.sleep(8)
    for u in again: r[u]=one(u); time.sleep(.4)
    R=[r[u] for u in U]
    with open(os.path.join(ROOT,"data","url_check.csv"),"w",newline="",encoding="utf-8") as f: w=csv.writer(f); w.writerow(["url","status","result","listed_as"]); w.writerows([*x,"source" if x[0] in src else "gap log"] for x in R)
    print("source URLs",dict(collections.Counter(r[2] for r in R if r[0] in src)),"| gap-log URLs",dict(collections.Counter(r[2] for r in R if r[0] not in src))); [print(" ",r) for r in R if r[2]!="ok"]
