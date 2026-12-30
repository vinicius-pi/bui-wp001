"""Checks docs/ against the audited outputs. Parses the HTML on its own; shares only the build step it re-runs. Exit code 0 = all pass.
  python scripts/verify_site.py"""
import csv, filecmp, json, os, re, subprocess, sys, tempfile
from html.parser import HTMLParser
from urllib.parse import unquote
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DOCS=os.path.join(ROOT,"docs")
sys.stdout.reconfigure(encoding="utf-8")
def read(*a):
    with open(os.path.join(ROOT,*a),encoding="utf-8",newline="") as f: return f.read()
FAILS=[]
def check(name,bad,info=""):
    bad=list(bad); print("FAIL" if bad else "PASS",name,info); [print("   ",b) for b in bad[:12]]
    if bad: FAILS.append(name)

VOID={"meta","link","img","br","input","hr","source"}; INLINE={"a","strong","em","code","span"}
class Page(HTMLParser):
    """ids, links, tables as lists of cell strings, and the text of <article> without citations, contents list and screen-only notes"""
    def __init__(s,text):
        super().__init__(convert_charrefs=True); s.ids=[]; s.links=[]; s.tables=[]; s.stack=[]; s.article=[]; s.unclosed=[]; s.refs={}; s.tags=set(); s.feed(text); s.close()
    def handle_starttag(s,t,a):
        a=dict(a); s.tags.add(t)
        if "id" in a: s.ids.append(a["id"])
        for k in ("href","src","srcset","data-phone"):
            if k in a: s.links.append((t,a.get("rel",""),a[k]))
        if t not in VOID: s.stack.append((t,a))
        if t=="table": s.tables.append([])
        if t=="tr": s.tables[-1].append([])
        if t in("td","th"): s.tables[-1][-1].append("")
        if t not in INLINE: s.article.append(" ")
    def handle_endtag(s,t):
        if not s.stack or s.stack[-1][0]!=t: s.unclosed.append(t); return
        s.stack.pop()
        if t not in INLINE: s.article.append(" ")
    def handle_data(s,d):
        T=[t for t,_ in s.stack]; cls=[c for _,a in s.stack for c in (a.get("class") or "").split()]
        if "td" in T or "th" in T: s.tables[-1][-1][-1]+=d
        ref=next((a["id"] for t,a in s.stack if t=="li" and a.get("id","").startswith("ref-")),None)
        if ref: s.refs[ref[4:]]=s.refs.get(ref[4:],"")+d
        elif "article" in T and not {"cite","toc","screen"}&set(cls): s.article.append(d)
H={f:read("docs",f) for f in sorted(os.listdir(DOCS)) if f.endswith(".html")}; G={f:Page(t) for f,t in H.items()}
MD=read("paper","BUI_WP001.md"); BODY=MD.split("---",2)[2]

# 1. links
check("six pages",{"index.html","wp001.html","data.html","canon.html","audit.html","note001.html"}^set(H))
bad=[]; n=0
for f,g in G.items():
    for t,rel,u in g.links:
        if re.match(r"https?://",u):
            if t!="a": bad.append(f"{f}: external {t} {u}")
            continue
        if u.startswith("data:,"): continue
        n+=1; path,_,frag=u.partition("#"); path=unquote(path) or f; full=os.path.join(DOCS,*path.split("/"))
        if not os.path.isfile(full) or path.startswith("/") or path.split("/")[-1] not in os.listdir(os.path.dirname(full)): bad.append(f"{f}: missing {u}")   # case-sensitive, as on GitHub Pages
        elif frag and frag not in G[path].ids: bad.append(f"{f}: no anchor {u}")
check("every internal link, stylesheet, script, image and download resolves; nothing loads from outside",bad,f"({n} references)")
check("ids are unique and tags close",[f"{f}: {x}" for f,g in G.items() for x in [i for i in set(g.ids) if g.ids.count(i)>1]+g.unclosed+[t for t,_ in g.stack]])
check(".nojekyll is present and empty",[] if os.path.isfile(os.path.join(DOCS,".nojekyll")) and not os.path.getsize(os.path.join(DOCS,".nojekyll")) else ["missing"])

# 2. raw Markdown
pat={"heading":r"(?m)^\s*#{1,6} |>#{1,6} |## ","bold":r"\*\*","table rule":r"\|\s*:?-{3,}","link":r"\]\(","citation":r"\[@","image":r"!\["}
check("no raw Markdown in any page",[f"{f}: {k} {t[max(0,m.start()-30):m.end()+30]!r}" for f,t in H.items() for k,p in pat.items() for m in re.finditer(p,t)])

# 3. design rules
CSS=read("docs","style.css"); css=re.sub(r"/\*.*?\*/","",CSS,flags=re.S); bad=[m[0] for m in re.finditer(r"box-shadow|text-shadow|filter:|(?:linear|radial|conic)-gradient|animation|transition|@keyframes|prefers-color-scheme|@import|url\(",css)]
bad+=[f"border-radius {v}" for v in re.findall(r"border-radius:\s*([^;}]+)",css) if any(float(x)>2 or u not in("","px") for x,u in re.findall(r"([\d.]+)([a-z%]*)",v))]
bad+=[f"colour {c}" for c in set(re.findall(r"#[0-9A-Fa-f]{3,8}\b",css))-{"#FFFFFF","#111111","#555555","#D4D4D4","#1B365D"}]
bad+=[f"{f}: {x}" for f,t in H.items() for x in re.findall(r'\sstyle="[^"]*"|<style|<svg|<iframe|<canvas',t)]+[f"{f}: tag {t}" for f,g in G.items() for t in g.tags&{"svg","style","iframe","canvas"}]
check("no banned CSS, colours, inline styles or icons",bad,f"({len(CSS.splitlines())} lines of CSS)")

# 4. parity
cells=lambda l: [c.strip() for c in re.sub(r"\*\*|`","",l).strip().strip("|").split("|")]
nocite=lambda s: re.sub(r"\[@[^\]]+\]","",s)
T=[[cells(l) for i,l in enumerate(b.strip().split("\n")) if i!=1] for b in re.findall(r"(?:^\|.*\n)+",nocite(BODY),flags=re.M)]
W=[[[c.strip() for c in r] for r in t] for t in G["wp001.html"].tables]
bad=[] if len(T)==len(W) else [f"{len(T)} tables in the paper, {len(W)} on the page"]
bad+=[f"table {i+1}: {a} != {b}" for i,(t,w) in enumerate(zip(T,W)) for a,b in zip(t+[None]*(len(w)-len(t)),w+[None]*(len(t)-len(w))) if a!=b]
check("wp001.html: every table cell equals the paper's",bad,f"({len(T)} tables, {sum(len(r) for t in T for r in t)} cells)")
text,refs=BODY.split("## References",1); text=nocite(text); text=re.sub(r"!\[(.*?)\]\(.*?\)",r"\1",text); text=re.sub(r"(?m)^\|[-:| ]+\|$","",text); text=re.sub(r"(?m)^(#+|\d+\.(?= \*\*)|-) ","",text)
plain=re.sub(r"[*`|]"," ",text); page="".join(G["wp001.html"].article)
norm=lambda s: re.sub(r"\s+","",s); a,b=norm(plain),norm(page); b=b[:-len("References")] if b.endswith("References") else b
i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
check("wp001.html: text equals the paper's, character by character",[] if a==b else [f"at {i}: paper {a[i-40:i+60]!r} page {b[i-40:i+60]!r}"],f"({len(re.findall(r'[0-9][0-9.,]*',plain)):,} numbers)")
R=dict(re.findall(r"(?m)^- \[(\w+)\] (.+)$",refs)); g=G["wp001.html"].refs
check("wp001.html: references and citations",[k for k in R if norm(re.sub(r"[*<>]","",R[k]))+k!=norm(re.sub(r"[*<>]","",g.get(k,"")))]+[k for k in re.findall(r"@(\w+)",BODY) if f'href="#ref-{k}"' not in H["wp001.html"]],f"({len(R)} works)")
with open(os.path.join(ROOT,"data","bui_wp001_panel.csv"),encoding="utf-8",newline="") as f: C=list(csv.reader(f))
summary,D=G["data.html"].tables
flag=C[0].index("dev_wage_flag"); want=[C[0]]+[[r[0],r[1]+("†" if r[flag]=="n<30" else "")]+r[2:] for r in C[1:]]
check("data.html: every panel cell equals the CSV",[f"{x} != {y}" for r,q in zip(want,D) for x,y in zip(r,q) if x!=y]+([] if [len(r) for r in want]==[len(r) for r in D] else ["shape"]),f"({len(C)-1} rows, {len(C[0])} columns, {sum(r.count('NA') for r in C)} NA)")
expected=[]
codes={}
for row in C[1:]:
    fields=dict(zip(C[0],row))
    ratio=float(fields["pro200_checkout_usd"])/float(fields["dev_wage_month_gross_nominal_usd"])
    count=int(fields["dev_wage_n_2024_2026"])
    codes[fields["country"]]=fields["iso3"]
    expected.append([fields["country"]+("†" if count<30 else ""),
                     ("$%.2f"%float(fields["pro200_checkout_usd"])).removesuffix(".00"),
                     "%.1f"%(ratio*40*52/12),"%.1f%%"%(100*ratio),f"{count:,}"])
expected.sort(key=lambda r:float(r[2]))
check("data.html: comparison matches checkout prices, pay and sample sizes",
      [r for i,r in enumerate(expected,1) if i>=len(summary) or r!=summary[i]]
      +([] if len(summary)==len(C) and re.findall(r'<tr data-code="([A-Z]+)">',H['data.html'])==
        [codes[e[0].rstrip("†")] for e in expected] else ["comparison shape or codes"]))
t1={r[0]:r for r in next(t for t in T if any(r[0].startswith("Nigeria") for r in t) and "Pro 200" in t[0])}
headline=[x for x in G["index.html"].tables if x[0][0]=="Country" and len(x[0])==5]
check("one seven-country overview with all headline rows",
      [] if len(headline)==1 and [r[0] for r in headline[0][1:]]==["United States","Brazil","India","Kenya","Egypt","Pakistan","Nigeria"] else ["overview missing or incomplete"])
X=headline[0] if headline else []
check("index.html: headline rows equal the paper's Table 1",[r for r in X[1:] if r[0] not in t1 or r!=[t1[r[0]][i] for i in (0,1,2,4,6)]])
S={c["bibkey"]:c for c in json.loads(read("data","canon.json"))}; K=G["canon.html"].tables[0][1:]
check("canon.html: every entry equals canon.json",[c["bibkey"] for c in S.values() if not any(r[0]==", ".join(c["authors"]) and r[1]==str(c["year"]) and r[2].startswith(c["title"]) and r[3]==c["gets_right"] and r[4]==c["misses"] for r in K)]+([] if len(K)==len(S) else ["count"]),f"({len(K)} works)")
A=read("PUBLIC_AUDIT.md"); A=re.sub(r"(?m)^(#+|\s*\d+\.|\s*-) ","",A.replace("\r","")); q="".join(G["audit.html"].article).replace("Commands to rebuild everything locally","",1)
check("audit.html: text equals PUBLIC_AUDIT.md",[] if norm(re.sub(r"[*`]","",A))==norm(re.sub(r"[*`]","",q)) else ["differs"])
sys.path.insert(0,os.path.join(ROOT,"scripts")); sys.dont_write_bytecode=True
import build_site
with tempfile.TemporaryDirectory() as tmp:
    build_site.build(tmp); fs=sorted(os.path.relpath(os.path.join(d,f),tmp) for d,_,x in os.walk(tmp) for f in x)
    check("docs/ is current: a fresh build gives the same bytes, SVG and data files included",[f for f in fs if not os.path.isfile(os.path.join(DOCS,f)) or not filecmp.cmp(os.path.join(tmp,f),os.path.join(DOCS,f),shallow=False)],f"({len(fs)} files)")
check("figures in docs/ are the files written by run_analysis.py",[f for f in os.listdir(os.path.join(ROOT,"figures")) if not filecmp.cmp(os.path.join(ROOT,"figures",f),os.path.join(DOCS,"figures",f),shallow=False) or f'src="figures/{f}"' not in H["wp001.html"]])

# Independent checks for the first screen, linked evidence and offline pilot.
home=H["index.html"]
panel={r[0]:dict(zip(C[0],r)) for r in C[1:]}
def extra(code):
    r=panel[code]
    price=float(r["pro200_checkout_usd"])-float(r["plus_checkout_usd"])
    return ("$%.2f"%price).removesuffix(".00"), price*40*52/(12*float(r["dev_wage_month_gross_nominal_usd"]))
br,br_hours=extra("BRA")
us,us_hours=extra("USA")
check("upgrade costs, illustrative scenarios and revision date",
      [s for s in (f"{br} a month in Brazil and {us} in the US",
                   f"{br_hours:.1f} hours of additional work here and {us_hours:.1f} there",
                   "first of these two illustrative scenarios","Serving budget in the first scenario",
                   "Paper revised "+build_site.META["revised"]) if s not in H["wp001.html"]])
with tempfile.TemporaryDirectory() as tmp:
    build_site.build(tmp,film_base="media")
    preview=read(tmp,"index.html")
    parsed=Page(preview)
    cuts={"media/for-whom-wide.mp4","media/for-whom-phone.mp4"}
    bad=[url for _,_,url in parsed.links if url.startswith("media/") and url not in cuts]
    bad+=list(cuts-{url for _,_,url in parsed.links})
    bad+=[x for x in ("for-whom-phone.jpg","for-whom.jpg","film.js") if x not in preview or not os.path.isfile(os.path.join(tmp,x))]
    bad+=[x for x in ('href="#film"','controls playsinline preload="none"', 'Read the transcript',
                       'Only the first uses January.', "0 with the right figures") if x not in preview]
    if not re.search(r'<div class="film-status" role="status" aria-live="polite"></div>',preview):
        bad.append("playback status must be empty until playback is requested")
    if "workspace-link.invalid" in preview or "Couldn’t play the film here" in preview:
        bad.append("invalid preview link or static error text")
    prices=[["Country","Local list price in USD","Hours of pay"]]
    for code in ("USA","BRA","KEN","NGA"):
        row=panel[code]
        price=float(row["pro200_checkout_usd"])
        hours=price*40*52/12/float(row["dev_wage_month_gross_nominal_usd"])
        prices.append([row["country"],f"${price:.2f}",f"{hours:.1f} h"])
    inflation=[["Index","Jan 2024","Feb 2024"],["CPI","5.7%","5.4%"],["CPIH","6.0%","5.6%"]]
    if parsed.tables!=[prices,inflation,X] or preview.count('class="cue"')!=9:
        bad.append("film transcript or price and inflation figures incomplete")
    cover=preview.partition('<section class="cover"')[2].partition('</section>')[0]
    if not (0 < preview.find('id="cover"') < preview.find('id="film"') < preview.find('class="spread"')
            < preview.find('id="note001"') < preview.find('id="about"')):
        bad.append("the film must open from the cover, before the research sections")
    if (preview.count('href="#film"')!=1 or 'class="plate watch" href="#film"' not in cover
            or 'cole-1836.jpg' not in cover or 'Introducing BUI' not in cover
            or 'class="film-close" href="#cover"' not in preview):
        bad.append("one film link on the painting and a route back to the cover required")
    if "autoplay" in preview or parsed.unclosed or parsed.stack or len(set(parsed.ids))!=len(parsed.ids):
        bad.append("autoplay or invalid preview markup")
    if not build_site.FILM_BASE and ('href="#film"' in home or ".mp4" in home):
        bad.append("unhosted film linked from public build")
    if build_site.FILM_BASE:
        urls={build_site.FILM_BASE+"/"+cut.split("/")[-1] for cut in cuts}
        actual={url for _,_,url in G["index.html"].links if ".mp4" in url}
        if not build_site.FILM_BASE.startswith("https://") or actual!=urls:
            bad.append("incorrect public film URLs")
        if home!=preview.replace('"media/','"'+build_site.FILM_BASE+'/'):
            bad.append("public film page differs from the offline edition")
    check("film preview has both cuts, poster images, controls and transcript",bad)
def pay_share(code,plan):
    row=panel[code]
    return 100*float(row[plan+"_checkout_usd"])/float(row["dev_wage_month_gross_nominal_usd"])
interviews=json.loads(read("data","results.json"))["E2_builders_lower_prices"]["all"]
facts=[f'Go costs <strong>{pay_share("NGA","go"):.2f}%</strong>',
       f'{pay_share("USA","pro200")*40*52/1200:.1f} hours of median gross developer pay in the US and {pay_share("KEN","pro200")*40*52/1200:.1f} hours in Kenya',
       f'In the US, <strong>{pay_share("USA","pro200"):.1f}%</strong>',
       f'{pay_share("BRA","pro200")*40*52/1200:.1f} hours here and {pay_share("USA","pro200")*40*52/1200:.1f} there',
       f'{interviews["mh_rd_pp"]:.1f} percentage points',f'{interviews["n"]:,} interviews',
       '135 tokens in English','155 in Brazilian Portuguese', 'No paid runs have been made',
       'wp001.html#s3-2','wp001.html#s4-3','wp001.html#s3-3','audit.html#where-the-thesis-failed-or-weakened']
check("homepage findings match checkout data and interview analysis",[f for f in facts if f not in home])
check("identity, support, disclosures and replication route",
      [f for f,h in H.items() if any(s not in h for s in ('index.html#about','index.html#support','https://github.com/vinicius-pi/bui-wp001'))]
      +[s for s in ('Vinicius','use AI extensively','API credits','disclose support','no right to approve','Proposed study') if s not in home]
      +[f for f in ('wp001.html','audit.html') if 'github.com/vinicius-pi/bui-wp001/tree/' not in H[f]])

sys.path.insert(0,os.path.join(ROOT,"scripts","site"))
review_key="popescu2026aihours"
cited=set(re.findall(r"@(\w+)",BODY))
bib=set(re.findall(r"(?m)^@\w+\{(\w+),",read("paper","BUI_WP001.bib")))
sources=json.loads(read("data","sources.json"))
sources_by_id={s["id"]:s for s in sources["sources"]}
check("all bibliography keys cited and the literature update is traceable",
      list(cited^bib)+list(cited^set(R))+
      [key for key in ("oh2026localised",review_key) if key not in S or key not in cited or key not in G["canon.html"].ids]+
      [key for key in ("review_aihours","bbc_target2") if key not in sources_by_id]+
      [key for key in ("title","url") if S[review_key][key]!=sources_by_id["review_aihours"][key]]+
      [s for s in ("modelled net earnings","median gross developer pay","26 literature entries") if s not in BODY]+
      [s for s in ("#popescu2026aihours","#oh2026localised","SSRN abstract") if s not in H["canon.html"]])
check("research agenda, sponsorship and pilot are distinct and reachable",
      [f for f,h in H.items() if 'index.html#agenda' not in h]+
      [i for i in ("entry","work","justice","agenda","support","pilot","about") if i not in G["index.html"].ids]+
      [s for s in ("personal sponsor","directly from a provider","spending limit","spreadsheet","legal aid","payment method") if s not in home])
agenda=home.split('<section id="agenda"',1)[-1].split('<section id="support"',1)[0]
support=home.split('<section id="support"',1)[-1].split('<section id="pilot"',1)[0]
check("proposed hardware comparison keeps evidence, speed and model changes distinct",
      [s for s in ('Proposed study','i3-1315U','8 GB RAM','24 claims','same model file',
                   'four versions together','verdict and the evidence separately','elapsed time',
                   'combination of model and machine','search script','href="#support"') if s not in agenda]+
      [s for s in ('id="hardware"', 'href="#agenda"') if s not in home])
check("equipment sponsorship, costs and editorial independence are explicit",
      [s for s in ('loaned workstation','remote GPU','reply to my email or DM','covered up front',
                   'optional hosted comparison','disclose support','no right to approve',
                   'href="#hardware"','note001.html#reproduce','rules for retries','/issues') if s not in support]+
      [s for s in ('href="index.html#agenda">Here’s how I’d test',) if s not in H["note001.html"]])
check("all five plan ratios use gross monthly developer pay",
      [(code,plan) for code,row in panel.items() for plan in ("go","plus","pro100","pro200","pro500")
       if not (abs(pay_share(code,plan)-float(row["pwr_"+plan+"_dev_pct"])) <= 0.0002)])
import score_pilot
import check_note001
packet=check_note001.load()
scores,changes=check_note001.audit(packet)
note=H["note001.html"]
expected_note=[["Method","Right verdict","Fully supported"]]+[
    [label,str(scores[k]["verdict"])+" / 18",str(scores[k]["evidence"])+" / 18"]
    for label,k in [("Qwen 2.5 1.5B","output"),("Same model, IDs beside values","copy_output"),
                    ("Always reject","reject"),("Exact lookup","lookup")]]
check("note 001: recorded replies, lookups, rejection control and 78 column changes",
      ([] if G["note001.html"].tables==[expected_note] else ["results table"])+
      [s for s in ("45 of 48","1 of 30","5.4 − 5.7 = −0.3","5.4 − 5.6 = −0.2",
                   "7 / 18","Seven replies hit the 24-token limit","check_note001.py","note001.json","2021.semeval-1.39",
                   "2106.05707","2025.findings-emnlp.135",*(d["url"] for d in packet["docs"].values()))
       if s not in note]+[s for s in ('href="note001.html"','href="note001.html#reproduce"') if s not in home])
bad=[]
for c in packet["cases"]:
    rows=check_note001.table(packet["docs"][c["doc"]])
    for wrong in ("999A 888B","MISSING?","", "310B 310A plus another cell"):
        if check_note001.decode(wrong,rows):bad.append(wrong)
    if c["gold"]!="MISSING":
        if check_note001.decode(" ".join(c["gold"].split()[::-1]),rows)==c["gold"]:bad.append(c["id"])
for changed in (packet["cases"][:-1],packet["cases"][1:]+packet["cases"][1:2],
                [dict(packet["cases"][0],gold="MISSING")]+packet["cases"][1:]):
    try: check_note001.audit(dict(packet,cases=changed))
    except ValueError: pass
    else: bad.append("damaged note data accepted")
check("note 001: missing, duplicate, invalid and mis-cited cases",bad)
tasks=score_pilot.load_tasks()
check("published prompt counts match the checked pilot",
      [lang for lang,n in (("en",[38,58,39]),("pt-BR",[45,62,48])) if [t["o200k_base"][lang] for t in tasks]!=n])
expected_answers={"invoices":str(74+39),"stock":"B,D","deduplicate":",".join(dict.fromkeys("07,13,04,13,07,10".split(",")))}
bad=[] if {t['id']:t['answer'] for t in tasks}==expected_answers else ["answer key"]
attempts=[dict(id=t["id"],language=l,output=" "+t["answer"]+" " if l=="en" else "",usd="0.01")
          for t in tasks for l in ("en","pt-BR")]
for t in tasks:
    for key in ("pt-BR","en","answer"):
        if t[key] not in home: bad.append(t["id"]+" missing "+key)
attempts[0]["output"]="incorrect"
result=score_pilot.score(tasks,attempts)
en,pt=[result["by_language"][lang] for lang in ("en","pt-BR")]
if not result["complete"] or en["correct"]!=2 or str(en["usd_per_correct"])!="0.015": bad.append("cost of failures")
if pt["correct"] or pt["usd_per_correct"] is not None or str(pt["usd"])!="0.03": bad.append("no correct answers")
partial=score_pilot.score(tasks,attempts[:-1])
if partial["complete"] or any(v["usd_per_correct"] is not None for v in partial["by_language"].values()): bad.append("partial batch")
for change in (dict(usd="-1"),dict(usd="NaN"),dict(language="fr"),dict(output=None),dict(id="stock")):
    try: score_pilot.score(tasks,[dict(attempts[0],**change)]+attempts[1:])
    except ValueError: continue
    bad.append("accepted invalid response "+repr(change))
check("paired tasks, failed attempts, partial runs, no successes and invalid input",bad)

# 5. size
r=subprocess.run(["git","-C",ROOT,"-c","core.quotepath=off","ls-files","-co","--exclude-standard"],capture_output=True,text=True,encoding="utf-8")
fs=[f for f in r.stdout.splitlines() if os.path.isfile(os.path.join(ROOT,f))]; mb=sum(os.path.getsize(os.path.join(ROOT,f)) for f in fs)/1e6
check("repository under 20 MB, no filing inside",([] if fs and mb<20 else [f"{mb:.1f} MB, git: {r.stderr.strip()}"])+[f for f in fs if re.search(r"(?i)s-1|sx1|prelim|424b",os.path.basename(f))],f"({len(fs)} files, {mb:.2f} MB)")

# 6. public path: nothing internal is tracked, and nothing private leaks into published files
tracked=subprocess.run(["git","-C",ROOT,"-c","core.quotepath=off","ls-files"],capture_output=True,text=True,encoding="utf-8").stdout.splitlines()
internal="REPLICATION"+"_AUDIT.md"
check("public path: no strategy/ or internal audit tracked, none in docs/",[f for f in tracked if f.startswith("strategy/") or os.path.basename(f)==internal]+[f for f in os.listdir(DOCS) if f==internal or f=="strategy"],f"({len(tracked)} tracked files)")
LEAK={"Windows path":r"(?i)\b[a-z]:[\\/]+(?:users|bui|windows|program)|\\+(?:users|pictures|appdata)\\+|appdata",
      "machine path":r"/home/[a-z]|/workspace/|/Users/[A-Za-z]",
      "internal note":r"(?i)stalled agent|subagent|ready for publication|\bstrategy[\\/]|"+internal.replace(".",r"\."),
      "filing copy":r"(?i)s-1_a|ipo prelim|pictures[\\/]+bui"}
me=os.path.abspath(__file__); bad=[]; n=0
for top in ("docs","paper","data","scripts"):
    for d,_,fs in os.walk(os.path.join(ROOT,top)):
        for f in fs:
            p=os.path.join(d,f)
            if os.path.abspath(p)==me or f.endswith((".gz",".pyc")): continue
            try: t=open(p,encoding="utf-8").read()
            except UnicodeDecodeError: continue
            n+=1; bad+=[f"{os.path.relpath(p,ROOT)}: {k} {t[max(0,m.start()-30):m.end()+30]!r}" for k,rx in LEAK.items() for m in [re.search(rx,t)] if m]
for f in ("README.md","PUBLIC_AUDIT.md","LICENSE","requirements.txt",".gitignore"):
    if os.path.isfile(os.path.join(ROOT,f)) and f!=".gitignore":
        n+=1; t=read(f); bad+=[f"{f}: {k}" for k,rx in LEAK.items() for m in [re.search(rx,t)] if m]
check("no machine paths, internal notes or filing names in docs/, paper/, data/, scripts/ or the top-level files",bad,f"({n} text files)")
print("ALL PASS" if not FAILS else f"{len(FAILS)} FAILED"); sys.exit(bool(FAILS))
