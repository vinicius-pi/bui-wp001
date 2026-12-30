"""Re-tabulate Anthropic's public interview file by country, streaming (nothing large touches disk).
Source: https://www.anthropic.com/institute/your-thoughts-on-ai/download/transcripts.jsonl.zip (CC BY 4.0, ~480 MB).
First run with --peek to print one record's keys."""
import sys, json, zlib, struct, urllib.request, collections, csv, os
URL="https://www.anthropic.com/institute/your-thoughts-on-ai/download/transcripts.jsonl.zip"
def lines():
    r=urllib.request.urlopen(urllib.request.Request(URL,headers={"User-Agent":"Mozilla/5.0"}),timeout=120)
    h=r.read(30); sig,ver,flag,meth,_,_,crc,cs,us,nl,xl=struct.unpack("<IHHHHHIIIHH",h)
    assert sig==0x04034b50 and meth==8,(hex(sig),meth)
    name=r.read(nl).decode(); r.read(xl); print("member:",name,file=sys.stderr)
    d=zlib.decompressobj(-15); buf=b""
    while not d.eof:
        c=r.read(1<<20)
        if not c: raise EOFError("Incomplete interview stream before deflate end")
        buf+=d.decompress(c); *full,buf=buf.split(b"\n")
        for l in full:
            if l.strip(): yield l
    if buf.strip(): yield buf
if __name__=="__main__":
    if "--peek" in sys.argv:
        for i,l in enumerate(lines()):
            o=json.loads(l); print({k:(str(v)[:300]) for k,v in o.items()})
            if i==1: break
    else:
        import re
        out=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw")
        quotes=sys.argv[1] if len(sys.argv)>1 else None      # optional path for candidate quotes (scratch only)
        N=collections.Counter(); T=collections.Counter(); X=collections.Counter(); Q=set(); cand=[]; bad=0
        wage=re.compile(r"salar|sal[aá]ri|minimum wage|sueldo|maaş|asgari|\bgaji\b|lương|gehalt|salaire|راتب|monthly income|taka|rupees|naira|shilling|per month",re.I)
        for l in lines():
            try: o=json.loads(l)
            except Exception: bad+=1; continue
            c=o.get("country") or "unknown"; N[c]+=1
            paths=set()
            for t in o["tags"]:
                q=t["question"]; Q.add((q,t.get("list"))); p=t["path"]
                for i in range(1,len(p)+1): paths.add((q," > ".join(p[:i])))
            for k in paths: T[(c,)+k]+=1
            use={p for q,p in paths if "last thing" in q.lower()}
            has=lambda s:any(p.endswith(s) for q,p in paths if "anthropic" in q.lower())
            sw=any(p.split(" > ")[0]=="Software and automation" for p in use)
            X[(c,int(sw),int(has("> Lower prices")),int(has("> Raise usage limits")),int(has("Develop AI more safely")),int(has("Improve access to it")))]+=1
            if quotes and has("> Lower prices"):
                for t in o["turns"]:
                    if t["role"]=="user" and wage.search(t["text"]) and re.search(r"price|cost|expens|pre[cç]|car[oa]\b|afford|\$|usd|d[oó]lar",t["text"],re.I):
                        cand.append((c,o["language"],o["id"],int(sw),t["text"][:600])); break
        with open(os.path.join(out,"survey_all_countries_tags.csv"),"w",newline="",encoding="utf-8") as f:
            w=csv.writer(f); w.writerow(["iso2","n_public_interviews","question","tag","people"])
            for (c,q,p),v in sorted(T.items()):
                if "anthropic" in q.lower() or ("last thing" in q.lower() and " > " not in p): w.writerow([c,N[c],q,p,v])
        with open(os.path.join(out,"survey_all_countries_cells.csv"),"w",newline="",encoding="utf-8") as f:
            w=csv.writer(f); w.writerow(["iso2","used_ai_for_software","asks_lower_prices","asks_raise_limits","asks_safer","asks_access","people"])
            for k,v in sorted(X.items()): w.writerow(list(k)+[v])
        if quotes: json.dump(cand,open(quotes,"w",encoding="utf-8"),ensure_ascii=False,indent=0)
        print("interviews",sum(N.values()),"countries",len(N),"bad",bad,"questions",sorted(map(str,Q)),"candidates",len(cand))
