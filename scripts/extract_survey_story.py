"""Country rows embedded in Anthropic's half-million-interview report (all 490,074 interviews).
The page's story-data.js holds: share asking for safer AI vs GDP (132 countries) and share asking for
better access mainly because of cost (104 countries, shown by the publisher only where >=15 such people)."""
import re, csv, json, os, urllib.request
URL="https://www.anthropic.com/institute/your-thoughts-on-ai/v/a722f4182e7e/analysis/story-data.js"
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw","survey_story_all_countries.csv")
s=urllib.request.urlopen(urllib.request.Request(URL,headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read().decode("utf-8")
pat=re.compile(r'\{"code":"(\w\w)","name":"([^"]+)","n":(\d+),"share":([\d.]+),"gdp":([\d.]+|null),"gap":')
cut=s.index('"expensive":{"points"')
rows=[(m.start(),)+m.groups() for m in pat.finditer(s)]
safe={x[1]:x for x in rows if x[0]<cut}; cost={x[1]:x for x in rows if x[0]>cut}
ppl={}
for m in re.finditer(r'\{"code":"(\w\w)","people":\[([\d,]+)\],"name":"([^"]+)".{0,120}?"n":(\d+)',s):
    p=[int(v) for v in m.group(2).split(",")]; c=m.group(1); n=int(m.group(4))
    if len(p)==7 and c in safe and abs(100*p[0]/n-float(safe[c][4]))<0.01: ppl.setdefault(c,p)
iso=json.loads(re.search(r'"shapeOf":(\{[^}]+\})',s).group(1))
if len(safe)!=132 or len(cost)!=104:
    raise ValueError("Incomplete or changed survey story, refusing to replace the raw table")
def country_name(name):
    return re.sub(r"\\x([0-9a-fA-F]{2})",lambda m:chr(int(m[1],16)),name)
with open(OUT,"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["iso2","iso3","country","n_interviews","safer_people","access_people","gdp_pc_working_age_usd_as_published","cost_main_share_pct","source_id"])
    for c in sorted(set(safe)|set(cost)):
        q=safe.get(c) or cost[c]; n=int(q[3])
        w.writerow([c,iso.get(c,"NA"),country_name(q[2]),n,round(float(safe[c][4])*n/100) if c in safe else "NA",ppl[c][1] if c in ppl else "NA",
                    "NA" if q[5]=="null" else q[5],cost[c][4] if c in cost else "NA","survey_rep2026data"])
print(len(safe),"safety rows;",len(cost),"cost rows;",len(ppl),"with access counts")
