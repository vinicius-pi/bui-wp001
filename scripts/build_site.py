"""Compile the audited outputs into docs/ (GitHub Pages: main -> /docs). Deterministic: same inputs, same bytes. Needs the markdown package.
  python scripts/build_site.py      after scripts/run_analysis.py; then run scripts/verify_site.py"""
import csv, json, os, re, shutil, sys
from html import escape
import markdown
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=lambda *a: os.path.join(ROOT,*a)
def read(*a):
    with open(P(*a),encoding="utf-8") as f: return f.read()
BUREAU="Bureau for Universal Intelligence"
REPO="https://github.com/vinicius-pi/bui-wp001"
EDITION=REPO+"/tree/main"
# The offline builder substitutes its local media directory.
FILM_BASE=REPO+"/releases/download/for-whom-v1"
ART={
    "wp001.html": dict(file="lackawanna-valley.jpg", width=1600, height=1074,
        artist="George Inness", title="The Lackawanna Valley", date="c. 1856",
        credit="National Gallery of Art, Washington, Gift of Mrs. Huttleston Rogers, 1945.4.1",
        url="https://www.nga.gov/artworks/30776-lackawanna-valley",
        alt="A figure on a hillside watches a steam train curve through a valley of farms and factories."),
    "data.html": dict(file="lane-1854.jpg", width=1600, height=888,
        artist="Fitz Henry Lane", title="The Golden State Entering New York Harbor", date="1854",
        credit="The Metropolitan Museum of Art, Purchase, Gift of Hanson K. Corning, by exchange, and Morris K. Jesup and Maria DeWitt Jesup Funds, 1974, 1974.33",
        url="https://www.metmuseum.org/art/collection/search/11395",
        alt="A three-masted ship under sail passes smaller vessels in New York Harbor."),
    "canon.html": dict(file="peto-1885.jpg", width=1320, height=867,
        artist="John Frederick Peto", title="Take Your Choice", date="1885",
        credit="National Gallery of Art, Washington, John Wilmerding Collection, 2025.89.13",
        url="https://www.nga.gov/artworks/126162-take-your-choice",
        alt="Worn books in blue, red and brown bindings spill out of a wooden crate."),
    "audit.html": dict(file="harnett-1877.jpg", width=1600, height=1076,
        artist="William Michael Harnett", title="The Banker’s Table", date="1877",
        credit="The Metropolitan Museum of Art, Purchase, Elihu Root Jr. Gift, 1956, 56.21",
        url="https://www.metmuseum.org/art/collection/search/10994",
        alt="A quill lies across two books beside coins, banknotes and a stamped envelope.")
}
HEADLINE=["United States","Brazil","India","Kenya","Egypt","Pakistan","Nigeria"]      # rows of Table 1 shown on the index page
HEADCOLS=[0,1,2,4,6]                                                                  # country, pay (n), Plus US$, Plus %, Pro 200 %
DOWNLOADS=[("data/bui_wp001_panel.csv","Country panel, 23 countries (CSV)"),("data/sources.json","Sources, access dates and gaps (JSON)"),
 ("data/canon.json","Literature canon (JSON)"),("paper/BUI_WP001.bib","References of the paper (BibTeX)")]

def md(text,tab=4):
    h=markdown.markdown(text,extensions=["tables","sane_lists"],tab_length=tab,output_format="html")
    h=h.replace(' style="text-align: right;"',' class="r"').replace(' style="text-align: left;"','')
    h=re.sub(r"(<tr>\s*)<td>([^<]{1,16})</td>",r'\1<td class="k">\2</td>',h)                  # short row names stay on one line
    return h.replace("<table>",'<div class="tw"><table>').replace("</table>","</table></div>")

def page(name,title,desc,body,wide=False,js=False,head=""):
    routes=(("wp001.html","Research"),("data.html","Compare countries"),("audit.html","Methods"),("index.html#agenda","Agenda"),("index.html#about","About"),("index.html#support","Support"))
    nav="".join(f'<a href="{u}"{" aria-current=page" if u==name else ""}>{t}</a>' for u,t in routes)
    top=f"""<header class="top"><div class="frame">
<a class="brand" href="index.html" aria-label="{BUREAU} home"><strong>BUI</strong><span>Bureau for<br>Universal<br>Intelligence</span></a>
<nav aria-label="Main">{nav}</nav></div></header>"""
    layout={"index.html":"front","data.html":"explorer wide","note001.html":"fieldnote"}.get(name,"library wide" if wide else "reading")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{head}<link rel="icon" href="data:,">
<link rel="stylesheet" href="style.css">
</head>
<body class="{layout}">
{top}<main>
{body.strip()}
</main>
{art_credit(name) if name in ART else ""}
<footer class="foot frame"><span>{BUREAU}</span>
<nav aria-label="Resources"><a href="canon.html">Literature</a><a href="data.html#downloads">Downloads</a><a href="audit.html#replicate">Replication</a><a href="{REPO}">GitHub</a><a href="wp001.html#bibtex">{"Cite WP001" if name=="note001.html" else "Cite"}</a></nav></footer>
{'<script src="compare.js"></script>' if name=="data.html" else ''}
{'<script src="reader.js"></script>' if layout=="reading" else ''}
{'<script src="table.js"></script>'+chr(10) if js else ''}</body>
</html>
"""

SRC=read("paper","BUI_WP001.md"); _,FRONT,BODY=SRC.split("---",2)
META=dict(re.findall(r'(?m)^(\w+): "?(.*?)"?$',FRONT)); TITLE,DATE=META["title"],META["date"]
YEAR=DATE.split()[-1]; MONTH=DATE.split()[1]
BIBTEX=f"""@techreport{{bui{YEAR}secondwall,
  title       = {{{{{TITLE}}}}},
  author      = {{{{{BUREAU}}}}},
  institution = {{{BUREAU}}},
  type        = {{Working Paper}},
  number      = {{001}},
  year        = {{{YEAR}}},
  month       = {MONTH[:3].lower()}
}}"""

def slug(h):
    m=re.match(r"(\d+)(?:\.(\d+))?\.? ",h)
    return "s"+m[1]+("-"+m[2] if m[2] else "") if m else re.sub(r"\W+","-",h.lower()).strip("-")

def figure(m):
    number, title = m[1].split(". ", 1)
    file = os.path.basename(m[2])
    def image(name, layout):
        svg = read("figures", name)
        w, h = re.search(r'width="(\d+)" height="(\d+)"', svg).groups()
        alt = re.search(r"<title>(.*?)</title><desc>(.*?)</desc>", svg)
        return f'<img class="{layout}" src="figures/{name}" width="{w}" height="{h}" alt="{alt[1]}. {alt[2]}">'
    return (f'<figure id="figure-{number.split()[-1]}"><figcaption><span>{number}.</span> {escape(title)}</figcaption>'
            f'<a href="figures/{file}" title="Open full-size figure">'
            + image(file, "wide-plot") + image(file.replace(".svg","_narrow.svg"), "narrow-plot")
            + '</a></figure>')

def reading_guide(key):
    if key == "table-1":
        header, rows = table1()
        pro = header.index("Pro 200")
        return (f"Go in Nigeria costs {rows['Nigeria'][header.index('Go')]} of median gross monthly developer pay. "
                f"Pro 200 costs {rows['United States'][pro]} in the United States, "
                f"{rows['Brazil'][pro]} in Brazil and {rows['Nigeria'][pro]} in Nigeria.")
    return {
        "table-2": "The symbol ρ measures how closely two rankings agree. A negative value means they tend to run in opposite directions.",
        "table-3": "Each bound is the highest possible share of weekly ChatGPT users who pay under the stated assumptions. The income restriction requires that share to stay level or rise as income increases.",
        "table-4": "Compare people who asked for lower prices with everyone else. The difference within countries is measured in percentage points.",
        "table-5": "The break-even ratio tells you how many Plus subscribers can switch to Go for each new buyer before revenue falls.",
    }[key]

def typeset_table(m):
    """Keep the source cell strings intact. Separate estimates from their qualifiers."""
    caption, key, table, note = m.groups()
    table = re.sub(r'<th\b', '<th scope="col"', table)
    table = re.sub(r'(<tr>\s*)<td([^>]*)>(.*?)</td>', r'\1<th scope="row"\2>\3</th>', table)
    table = re.sub(r'(<td[^>]*>[^<]*?) (\([^<]*\))</td>', r'\1 <small>\2</small></td>', table)
    table = table.replace('>NA</td>', '><small>NA</small></td>')
    return (f'<section class="exhibit" aria-labelledby="{key}">{caption}'
            f'<p class="guide screen">{escape(reading_guide(key))}</p>'
            f'<div class="tw" tabindex="0" role="region" aria-labelledby="{key}">'
            f'<table aria-labelledby="{key}">{table}</table></div>{note}</section>')

def art_credit(page):
    a=ART[page]
    return f"""<p class="frame art-credit screen" id="art">{a['artist']}, <a href="{a['url']}"><em>{a['title']}</em></a>, {a['date']}. {a['credit']}. Public domain.</p>"""

def artwork(page):
    a=ART[page]
    credit=f"{a['artist']}, {a['title']} ({a['date']}). {a['credit']}."
    return f"""<a class="landscape" href="#art" title="{escape(credit)}" data-credit="{escape(credit)}">
<img src="{a['file']}" width="{a['width']}" height="{a['height']}" alt="{escape(a['alt'])}"></a>"""

def contents(sections):
    links="".join(f'<li><a href="#{anchor}">{text}</a></li>' for anchor,text in sections)
    return f"""<nav class="toc" aria-label="Contents">
<div class="toc-head"><span>Contents</span><button type="button" hidden aria-expanded="false" aria-controls="sections">Contents</button><a href="#start" aria-label="Back to the top">Top ↑</a></div>
<ol id="sections">{links}</ol></nav>"""

def paper():
    text,refs=BODY.split("## References",1)
    entries=re.findall(r"(?m)^- \[(\w+)\] (.+)$",refs); no={k:i for i,(k,_) in enumerate(entries,1)}
    def cite(m):
        ks=sorted((k.strip().lstrip("@") for k in m[1].split(";")),key=no.__getitem__)
        return '<span class="cite">['+", ".join(f'<a href="#ref-{k}">{no[k]}</a>' for k in ks)+"]</span>"
    text=re.sub(r"\[(@[^\]]+)\]",cite,text); text=re.sub(r"(?m)^!\[(.*?)\]\((.*?)\)$",figure,text)
    h=md(text); toc=[]
    def head(m):
        t=m[2]; i=slug(re.sub(r"<[^>]+>","",t))
        if m[1]=="2": toc.append((i,t))
        return f'<h{m[1]} id="{i}">{t}</h{m[1]}>'
    h=re.sub(r"<h([23])>(.*?)</h\1>",head,h)
    h=re.sub(r"<p>(<strong>Table \d+\. )",r'<p class="cap">\1',h); h=re.sub(r"(</table></div>\s*)<p><em>",r'\1<p class="note"><em>',h)
    h=re.sub(r"(<h1>.*?</h1>\s*)<p>",r'\1<p class="byline">',h,count=1)
    h=h.replace('<h1>The Second Wall: ', '<h1>The Second <em>Wall</em><span class="colon">:</span> <span class="subtitle">',1).replace('</h1>','</span></h1>',1)
    h=h.replace(f'<strong>{BUREAU}, Working Paper',f'<strong><span>{BUREAU},</span> Working Paper',1)
    h=re.sub(r'<p class="cap"><strong>Table (\d+)\. ',r'<p class="cap" id="table-\1"><strong><span>Table \1.</span> ',h)
    h=re.sub(r'(<p class="cap" id="(table-\d+)".*?</p>\s*)<div class="tw"><table>(.*?)</table></div>'
             r'(\s*<p class="note">.*?</p>)',typeset_table,h,flags=re.S)
    for f in ("data/bui_wp001_panel.csv","data/sources.json","data/canon.json"): h=h.replace(f"<code>{f}</code>",f'<a href="{f}"><code>{f}</code></a>')
    li="\n".join(f'<li id="ref-{k}">{re.sub(r"^<p>|</p>$","",md(t))} <code>{k}</code></li>' for k,t in entries)
    toc.extend([("references","References"),("bibtex","Cite this paper")])
    first,rest=h.split('<h2 id="abstract">',1)
    abstract,chapters=rest.split('<h2 id="s1">',1)
    body=f"""<article id="paper" class="frame">
<header id="start" class="opener">
<div>{first.strip()}
<p class="screen project">Led by Vinicius in Brazil · <a href="index.html#about">Authorship and AI assistance</a><br>Paper revised {escape(META["revised"])} · <a href="canon.html#prior">Prior work</a></p></div>{artwork("wp001.html")}
</header>
<div class="tools screen" id="print">
<a href="#abstract">Read paper ↓</a><a href="#bibtex">Cite</a>
<a href="data.html#downloads">Data</a><a href="{EDITION}">Code</a><a href="canon.html">Literature</a><a href="audit.html">Audit</a>
<button type="button" class="print" hidden>Print / PDF</button>
<noscript>Press Ctrl+P or Cmd+P to print or save a PDF.</noscript>
</div>
<div class="reader">
{contents(toc)}
<div class="text">
<h2 id="abstract">{abstract.strip()}
<h2 id="s1">{chapters.strip()}
<h2 id="references">References</h2>
<ol class="refs">
{li}
</ol>
<section class="screen citation">
<h2 id="bibtex">Cite this paper</h2>
<pre id="bib">{escape(BIBTEX,quote=False)}</pre>
<p><button type="button" class="copy" data-copy="bib" hidden>Copy BibTeX</button></p>
<p class="ui">The works cited in the paper are in <a href="paper/BUI_WP001.bib">BUI_WP001.bib</a>.</p>
</section>
</div></div></article>
<dialog id="source-note" class="screen" aria-labelledby="source-title">
<form method="dialog"><strong id="source-title">Reference</strong><button>Close ×</button></form>
<div class="source-text"></div><a class="reference-link">View in references ↓</a></dialog>"""
    d=DATE.split(); mon="January February March April May June July August September October November December".split().index(d[1])+1
    plain=lambda s: re.sub(r"\s+"," ",re.sub(r"[*<>]","",s)).strip()
    abstract=plain(re.sub(r"\[@[^\]]+\]","",BODY.split("## Abstract",1)[1].split("\n## ",1)[0]))
    tags=[("citation_title",TITLE),("citation_author",BUREAU),("citation_publication_date",f"{d[2]}/{mon:02d}/{int(d[0]):02d}"),("citation_date",f"{d[2]}/{mon:02d}/{int(d[0]):02d}"),
          ("citation_technical_report_institution",BUREAU),("citation_technical_report_number","001"),("citation_language","en"),
          ("citation_keywords","AI pricing; affordability; developer wages; access to AI; compute policy; price discrimination"),("citation_abstract",abstract)]
    tags+=[("citation_reference",plain(t)) for _,t in entries]
    meta="".join(f'<meta name="{k}" content="{escape(v)}">\n' for k,v in tags)
    return page("wp001.html",f"{TITLE} | BUI Working Paper No. 001","Working Paper No. 001: what ChatGPT subscriptions cost developers in 23 countries, as a share of their pay, and what users say and do about it.",body,js=True,head=meta)

def table1():
    b=BODY[BODY.index("**Table 1."):]; rows=[[c.strip() for c in l.strip("|").split("|")] for l in re.search(r"(?m)(^\|.*\n)+",b)[0].strip().split("\n")]
    return rows[0],{r[0]:r for r in rows[2:]}

def comparisons():
    """Keep the cover, comparison and compact table on the same rounding rules."""
    with open(P("data","bui_wp001_panel.csv"),encoding="utf-8",newline="") as f:
        return {r["iso3"]:dict(country=r["country"],price=f'${float(r["pro200_checkout_usd"]):,.2f}'.removesuffix(".00"),
                               hours=f'{float(r["pro200_hours_of_dev_work"]):.1f}',
                               share=f'{float(r["pwr_pro200_dev_pct"]):.1f}%',
                               n=f'{int(r["dev_wage_n_2024_2026"]):,}',thin=r["dev_wage_flag"]=="n<30")
                for r in csv.DictReader(f)}

def index(film_base=FILM_BASE):
    watch=film=""
    if film_base:
        watch=('<span class="film-label"><span class="play-mark" aria-hidden="true"></span>'
               'Introducing BUI<span class="runtime">1:14</span></span>')
        film=read("scripts","site","film.html.in").replace("{{MEDIA}}",escape(film_base.rstrip("/")))
    cover_link=('class="plate watch" href="#film" aria-label="Introducing BUI · 1:14. Play For whom?"'
                if film else 'class="plate" href="#art" aria-label="About The Oxbow by Thomas Cole"')
    head,rows=table1(); cls=lambda i: ' class="r"' if i else ""
    names={2:"Plus at checkout, US$",4:"Plus, % of pay",6:"Pro 200, % of pay"}
    th="".join(f"<th{cls(i)}>{escape(names.get(i,head[i]))}</th>" for i in HEADCOLS)
    tr="\n".join("<tr>"+"".join(f"<td{cls(i)}>{escape(rows[c][i])}</td>" for i in HEADCOLS)+"</tr>" for c in HEADLINE)
    panel=comparisons()
    us,ke=panel["USA"],panel["KEN"]
    interview=json.loads(read("data","results.json"))["E2_builders_lower_prices"]["all"]
    go=rows["Nigeria"][head.index("Go")]
    pro=rows["United States"][head.index("Pro 200")]
    tasks=json.loads(read("scripts","site","pilot.json"))
    counts={lang:sum(t["o200k_base"][lang] for t in tasks) for lang in ("en","pt-BR")}
    pairs="".join(f'<li><p lang="pt-BR">{escape(t["pt-BR"])}</p><p>{escape(t["en"])}</p>'
                  f'<p>Expected output <code>{escape(t["answer"])}</code></p></li>' for t in tasks)
    if us["price"]!=ke["price"]: raise ValueError("Revisit the cover comparison after a price change")
    return page("index.html",BUREAU,"Working papers on who can afford advanced AI, released with their data, sources and replication audit.",f"""
<div class="frame">
<section class="cover" id="cover">
<div class="lead">
<p class="edition">Working Paper 001 <span>/</span> {MONTH} {YEAR}</p>
<h1>The Second <em>Wall</em></h1>
<p class="dek">At {us["price"]} a month, ChatGPT Pro costs {us["hours"]} hours of median gross developer pay in the US and {ke["hours"]} hours in Kenya.</p>
<div><a class="read" href="wp001.html">Read the paper <span aria-hidden="true">→</span></a>
<p class="project">By <a href="#about">Vinicius, a law student in Brazil</a></p>
<p class="project">Next study · <a href="#agenda">What would a better computer change?</a></p></div>
</div>
<a {cover_link}><img src="cole-1836.jpg" width="2000" height="1366" alt="Storm clouds clear over a sunlit bend of the Connecticut River, seen from the wooded slopes of Mount Holyoke.">{watch}</a>
</section>
{film}<section class="spread">
<div><h2>Hours of median gross developer pay</h2>
<p>ChatGPT Pro · {us["price"]} a month</p>
<a href="data.html">Compare {len(panel)} countries →</a></div>
<p>United States<strong>{us["hours"]}&#8239;h</strong></p>
<p>Kenya<strong>{ke["hours"]}&#8239;h</strong></p>
</section>
<div class="findings">
<section id="go-pro">
<h2>What {pro} of pay buys</h2>
<p>In Nigeria, ChatGPT Go costs <strong>{go}</strong> of median gross monthly developer pay. In the US, <strong>{pro}</strong> buys the $200 Pro plan.</p>
<p class="note">The plans have different usage limits. Pay estimates draw on {panel["NGA"]["n"]} Nigerian and {us["n"]} US survey responses.</p>
<a href="wp001.html#s3-2">Check both plans in Table 1</a></section>
<section id="interviews">
<h2>Who asked for lower prices?</h2>
<p>In Anthropic’s interviews, people who last used AI for software or automation were <strong>{interview["mh_rd_pp"]:.1f} percentage points</strong> more likely to ask for lower prices than other users in the same country.</p>
<p class="note">Exploratory analysis of {interview["n"]:,} interviews with Claude users. People who never tried Claude are missing.</p>
<a href="wp001.html#s4-3">Read the interview analysis</a></section>
</div>
<div class="notes">
<section><h2>What a subscription costs</h2>
<p>The US and Kenyan prices match. The same subscription takes {us["share"]} of a US developer’s median gross monthly pay and {ke["share"]} in Kenya. The estimates use {us["n"]} US pay responses and {ke["n"]} Kenyan responses, assuming a 40-hour workweek. <a href="data.html#hours">See the calculation</a>.</p>
<p>In the 22 countries with usage data, national income predicts Claude usage at least as well as the price-to-pay ratio. The study cannot isolate the effect of price on usage.</p>
<p class="resources"><a href="canon.html#prior">Related studies</a> <a href="wp001.html#print">Print / PDF</a> <a href="wp001.html#bibtex">Cite paper</a> <a href="audit.html">Replication audit</a></p></section>
<section>
<h2>Prices as a share of monthly pay</h2>
<div class="tw" tabindex="0" role="region" aria-label="Selected countries"><table>
<thead><tr>{th}</tr></thead>
<tbody>{tr}</tbody>
</table></div>
<p class="note">Seven of 23 countries from <a href="wp001.html#s3-2">Table 1</a>. Gross pay from the Stack Overflow Developer Survey, 2024–2026, pooled nominal medians. The number of responses is in parentheses. OpenAI checkout prices and exchange rates as of {DATE}.</p>
</section></div>
<section id="note001" class="notes">
<div><p class="edition">Research note 001 · December 2026</p>
<h2><a href="note001.html">Seven correct verdicts from the wrong evidence</a></h2></div>
<div><p>A small model on my laptop picked the wrong cells in a UK inflation table. The calculation still rejected the false claim. That happened seven times in 18 checks.</p>
<p class="resources"><a href="note001.html">Read the note</a> <a href="note001.html#reproduce">Reproduce the checks</a></p></div>
</section>
<section id="about" class="notes">
<div><h2>About the Bureau</h2>
<p>The Bureau for Universal Intelligence is an independent research project based in Brazil. It examines how local incomes and access to computing power shape the work people can do with AI.</p>
<p class="resources"><a href="#agenda">Research agenda</a> <a href="#support">Support BUI</a> <a href="{REPO}">GitHub</a></p></div>
<div><h2>Why I started BUI</h2>
<p>I’m Vinicius, a law student in Brazil. I use AI extensively for programming, research and writing. It helped me build this site. I started BUI with a question about my own work. How much would the same tools cost me if I lived elsewhere?</p>
<p>In Brazil the checkout price for ChatGPT Pro was lower than in the US. Measured in median gross developer pay, it still took {panel["BRA"]["hours"]} hours here and {us["hours"]} there.</p>
<p>I thought that gap might help explain where people use AI. <a href="audit.html#where-the-thesis-failed-or-weakened">National income predicted usage at least as well.</a> I can measure a price difference. I still can’t tell you how many people it kept out.</p>
<p class="note">I direct the research and take responsibility for what BUI publishes. The <a href="{EDITION}">code and inputs</a> are available for anyone to check.</p></div>
</section>
<section id="agenda" class="notes">
<div><h2>Research agenda</h2>
<p class="edition">Proposed study · Brazil</p>
<h3>What would a better computer change?</h3>
<p>In <a href="note001.html">my first experiment</a>, I asked for a change from January to February. The model picked two numbers from February. The calculation still rejected the false claim.</p>
<p>With only one small model on one machine, I couldn’t tell whether more computing power would help me find better evidence or simply get the same answer sooner.</p>
<dl class="machines">
<dt>Baseline configuration</dt><dd>Intel Core i3-1315U · 8 GB RAM<br>Intel UHD integrated graphics</dd>
<dt>Proposed comparison</dt><dd>A workstation capable of running both the original model and a larger one.</dd>
</dl>
<p class="resources"><a href="#support">Support the comparison</a></p></div>
<div class="questions">
<section id="work"><h3>Can I trust the answer?</h3>
<p>I’d take eight Brazilian statistical releases and write three claims about each. One true, one false, one impossible to settle from the excerpt. I’d fix the answers and acceptable evidence before running anything.</p>
<p>Each of the 24 claims gets two phrasings in Portuguese and two in English. The sources stay in Portuguese. I’d score the verdict and the evidence separately. A lucky guess earns no credit for evidence. I’d report the four versions together so one claim can’t count as four independent tests.</p></section>
<section id="hardware"><h3>Is it faster, or can it do a different job?</h3>
<p>First I’d run the same model file on both machines with the same prompts and settings. I’d record completion, elapsed time, memory use and any changes in the answers. A faster run alone tells me nothing about the time a reader spends checking it.</p>
<p>Then I’d try a larger model. If it won’t fit on the laptop, I’ll record that as a limit. Any improvement with a different model belongs to the combination of model and machine.</p></section>
<section id="entry"><h3>Which methods can a reader reproduce on an ordinary laptop?</h3>
<p>In the first experiment a simple lookup got all 18 checks right. I’d already told it exactly which fields to use. This time a search script has to find them in the same excerpts the models see.</p>
<p>I’d try the script on my laptop and publish a spreadsheet so readers can check the arithmetic. I’d also compare free and paid hosted models where available, recording any required payment method, deposit, actual use and failed attempts in Brazil.</p></section>
<section id="justice"><h3>Would a reporter use it?</h3>
<p>I’d like a Brazilian reporter or legal aid researcher to suggest a public claim they’ve had to check. A useful test is whether a second reader can find the evidence from the citation alone.</p></section>
</div>
</section>
<section id="support" class="notes">
<div><h2>Support the Bureau</h2>
<p>I’m seeking a personal sponsor for <a href="#agenda">BUI’s next study</a> on whether access to more computing power improves the reliability of AI-assisted research.</p>
<p>A loaned workstation in Brazil or access to a remote GPU would allow me to compare the same tasks across two systems. A lab interested in running the tests independently can begin by <a href="note001.html#reproduce">reproducing the first experiment</a>.</p>
<p>If I’ve been in touch, please reply to my email or DM with a brief description of the equipment and its availability.</p>
<p class="note">For public offers or introductions, <a href="{REPO}/issues">open a GitHub issue</a>. Please keep contact details, addresses and credentials private.</p></div>
<div><h2>What I’ll publish</h2>
<p>Before the comparison, I’ll publish the test plan, model versions, time limits and rules for retries. Afterwards I’ll release the claims, source excerpts, prompts, scoring code and results for each machine, including failures.</p>
<p>Readers will be able to distinguish gains in accuracy from gains in speed and see which methods they can reproduce on their own equipment.</p>
<p>I also welcome introductions to Brazilian journalists who check public claims and bilingual readers who can review the Portuguese and English prompts.</p>
<p class="note">We’ll agree on the scope, duration and spending limit in advance. Any delivery, import fees and return shipping must be covered up front by the sponsor. API credits directly from a provider would cover only the optional hosted comparison.</p>
<p class="note">I’ll disclose support with the results. Sponsors have no right to approve findings or prevent publication.</p>
<p class="resources"><a href="#hardware">How I’d compare the machines</a> <a href="#pilot">Inspect the pilot</a></p></div>
</section>
<section id="pilot" class="notes">
<div><p class="edition">Methods note · Pilot</p>
<h2>What a token count leaves out</h2>
<p class="note">An earlier test of the scoring procedure. These three examples are separate from the proposed hardware study.</p></div>
<div><p>Three prompts ask a model to total unpaid invoices, flag low stock and remove duplicate records. Their text takes <strong>{counts["en"]} tokens in English</strong> and <strong>{counts["pt-BR"]} in Brazilian Portuguese</strong> with <a href="wp001.html#s3-3">one tokenizer</a>.</p>
<p>I can count the tokens for free. It takes a model run to find out whether the answer is right. One mistake could wipe out the savings from a shorter prompt.</p>
<details><summary>Inspect the tasks and scoring rules</summary>
<p>These counts cover only the wording below, using <code>o200k_base</code>. Wording matters. No paid runs have been made for this pilot.</p>
<ol>{pairs}</ol>
<p>Use one fixed model version and settings, a fresh session per prompt, one attempt each and no tools. Send only the prompt. Score the exact answer after trimming outer whitespace. Count failures and their costs.</p>
<p>For each language, divide the total metered cost by the number of correct answers. If none pass, report the failures and total cost without a ratio. If the cap stops the run, report it as incomplete.</p>
<p>This pilot tests the procedure. A few examples cannot establish a general language effect.</p>
<p><a href="pilot.json" download>Prompt pairs and answer key (JSON)</a> · <a href="score_pilot.py" download>Offline scorer (Python)</a></p>
<p>Save both files together. Run <code>python score_pilot.py</code> for a blank response sheet. To recheck the counts, run <code>python score_pilot.py --tokens</code> with tiktoken and the vocabulary cached.</p></details>
<p class="note">For each run I’d report the model version, settings, usage, rates and scores, including any advantage for Portuguese.</p></div>
</section>
<p id="art" class="note credit">Cover painting by Thomas Cole, <a href="https://www.metmuseum.org/art/collection/search/10497"><em>View from Mount Holyoke, Northampton, Massachusetts, after a Thunderstorm—The Oxbow</em></a>, 1836. The Metropolitan Museum of Art, Gift of Mrs. Russell Sage, 1908. 08.228. <a href="https://www.metmuseum.org/about-the-met/policies-and-documents/open-access">CC0</a>.</p>
</div>
""")

def explorer():
    panel=comparisons()
    def column(code,label):
        row=panel[code]
        options="".join(f'<option value="{iso}"{" selected" if iso==code else ""}>{escape(r["country"])}</option>'
                        for iso,r in sorted(panel.items(),key=lambda item:item[1]["country"]))
        return f"""<div class="stat">
<div class="choice"><span>{row["country"]}</span><select hidden aria-label="{label} country">{options}</select></div>
<div aria-live="polite" aria-atomic="true">
<div class="value"><strong>{row["hours"]}</strong> hours</div>
<div class="scale" aria-hidden="true"></div>
<p class="sample"><span>{row["share"]} of monthly pay</span><span>{row["n"]} responses</span></p>
<p class="caution" hidden>Fewer than 30 responses. Treat this estimate as approximate.</p>
</div></div>"""
    summary="".join(f'<tr data-code="{iso}"><td>{escape(r["country"])}{"†" if r["thin"] else ""}</td>'
                    f'<td class="r">{r["price"]}</td><td class="r">{r["hours"]}</td><td class="r">{r["share"]}</td><td class="r">{r["n"]}</td></tr>'
                    for iso,r in sorted(panel.items(),key=lambda item:float(item[1]["hours"])))
    return f"""<section class="compare"><div class="frame">
<div class="question"><h1>What does {panel["USA"]["price"]} cost in hours?</h1><p>{DATE.split()[0]} {MONTH[:3]} {YEAR}</p></div>
<p class="unit">One month of ChatGPT Pro at median gross developer pay.</p>
<div class="pair">{column("USA","First")}{column("KEN","Second")}</div>
</div></section>
<div class="frame">
<nav class="actions" aria-label="Data links"><a href="#countries">Compare all {len(panel)} countries ↓</a><a href="#hours">How we calculate hours ↓</a><a href="data/bui_wp001_panel.csv" download>Download CSV ↓</a></nav>
<section class="paper-link" id="study"><div><p class="edition">Working Paper 001</p><h2><a href="wp001.html">The Second <em>Wall</em></a></h2>
<p>AI subscription prices, skilled wages and the politics of access in 23 countries.</p><a class="read" href="wp001.html">Read paper →</a></div>
{artwork("data.html")}</section>
<div class="study"><section id="countries"><h2>All countries</h2>
<p class="ui">ChatGPT Pro, $200 tier. Checkout prices in US dollars on {DATE}.</p>
<div class="tw" tabindex="0" role="region" aria-label="ChatGPT Pro comparison"><table id="summary" class="sortable">
<thead><tr><th>Country</th><th class="r">Price</th><th class="r">Hours</th><th class="r">Pay share</th><th class="r">Responses</th></tr></thead>
<tbody>{summary}</tbody></table></div>
<p class="note">† Fewer than 30 pay responses. These estimates are approximate.</p></section>
<section id="hours"><h2>How we calculate hours</h2>
<p>We divide the local checkout price by median gross monthly developer pay, then multiply by 173⅓ hours. This assumes a 40-hour week over 52 weeks a year.</p>
<p>The result expresses the price in hours of gross pay. It does not measure actual hours worked or take-home pay. Each ruler uses the same scale as its neighbour, with the larger value rounded up to the next ten hours.</p>
<p>Pay comes from the pooled 2024–2026 Stack Overflow Developer Surveys. Checkout prices come from OpenAI’s configuration at the exchange rates on {DATE}.</p>
<p><a href="wp001.html#s3-2">Read the analysis</a> · <a href="#table">Full data panel</a></p>
</section></div></div>"""

def data():
    with open(P("data","bui_wp001_panel.csv"),encoding="utf-8",newline="") as f: rows=list(csv.reader(f))
    head,rows=rows[0],rows[1:]; ix={k:i for i,k in enumerate(head)}
    isnum=[all(r[i]=="NA" or re.fullmatch(r"-?\d+(\.\d+)?",r[i]) for r in rows) and not k.endswith("year") for i,k in enumerate(head)]
    thin=[r for r in rows if r[ix["dev_wage_flag"]]=="n<30"]
    def cell(r,i):
        v=escape(r[i],quote=False)
        if head[i]=="country": return f'<td class="pin" data-s="{v}">{v}{"†" if r in thin else ""}</td>'
        return f'<td{" class=r" if isnum[i] else ""}>{v}</td>'
    th="".join(f'<th scope="col"{" class=pin" if k=="country" else " class=r" if isnum[i] else ""}>{k}</th>' for i,k in enumerate(head))
    tr="\n".join("<tr>"+"".join(cell(r,i) for i in range(len(head)))+"</tr>" for r in rows)
    note=", ".join(f'{r[ix["country"]]} (n = {r[ix["dev_wage_n_2024_2026"]]})' for r in sorted(thin,key=lambda r:int(r[ix["dev_wage_n_2024_2026"]])))
    dl="\n".join(f'<li><a href="{f}" download><span>{t}</span><small>{os.path.getsize(P(*f.split("/")))/1000:,.0f} kB ↓</small></a></li>' for f,t in DOWNLOADS)
    return page("data.html","Compare countries | BUI","Compare the cost of ChatGPT Pro in hours of developer pay across 23 countries.",f"""
{explorer()}
<div class="frame raw">
<div class="files">
<div><p class="edition">Working paper 001</p><h2>Research <em>data</em></h2>
<p>Explore all {len(head)} columns behind <a href="wp001.html">The Second Wall</a>. The panel includes prices, pay, usage and survey responses for {len(rows)} countries.</p>
<a href="#columns">Guide to the columns ↓</a></div>
<div>
<h2 id="downloads">Downloads</h2>
<ul>
{dl}
</ul></div></div>
<h2 id="table">Country panel</h2>
<form class="filter" data-for="panel" hidden>
<label>Search rows<input name="rows" type="search" placeholder="Country or value" autocomplete="off"></label>
<label>Show columns containing<input name="cols" type="search" placeholder="plus, survey, gdp" autocomplete="off"></label>
<output></output>
<button type="reset">Clear filters</button>
</form>
<div class="tw tall" tabindex="0" role="region" aria-label="Country panel"><table id="panel" class="sortable">
<thead><tr>{th}</tr></thead>
<tbody>
{tr}
</tbody>
</table></div>
<p class="note">† Fewer than 30 pay responses: {note}. Read every column built on developer pay as a rough indication only in these rows. NA: no value was found or published; the reasons are listed under "gaps" in <a href="data/sources.json">sources.json</a>.</p>
<h2 id="columns">Reading the columns</h2>
<ul>
<li><code>dev_wage_*</code>: median pay of employed professional developers, Stack Overflow 2024–2026 pooled, gross. <code>dev_wage_flag</code> marks samples under 30.</li>
<li><code>*_list_usd</code>, <code>*_checkout_usd</code>, <code>*_statutory_tax_usd</code>: ChatGPT price as listed, with the tax OpenAI's checkout states, and with statutory tax where the checkout states none.</li>
<li><code>pwr_*_dev_pct</code>: checkout price as a percentage of one month's developer pay.</li>
<li><code>claude_*</code>, except the iOS price: Anthropic Economic Index, October 2026.</li>
<li><code>survey_*</code> and <code>public_*</code>: Anthropic's interviews of Claude users, full sample and published transcripts.</li>
<li><code>dev_any_chinese_llm_pct</code>, <code>dev_switched_for_cost_pct</code>: Stack Overflow Developer Survey 2026.</li>
</ul>
</div>
""",wide=True,js=True)

ORG=re.compile(r"^(World Bank|United Nations|Microsoft|OpenAI|Anthropic|DeepSeek)")
def canon():
    C=json.loads(read("data","canon.json")); sur=lambda a: a if ORG.match(a) or " " not in a else a.split()[-1]
    C.sort(key=lambda c:(sur(c["authors"][0]).lower(),c["year"],c["title"]))
    e=lambda s: escape(str(s),quote=False)
    tr="\n".join(f'<tr id="{c["bibkey"]}"><td data-s="{escape(sur(c["authors"][0]))}">{e(", ".join(c["authors"]))}</td><td>{c["year"]}</td><td><a href="{escape(c["url"])}">{e(c["title"])}</a><span class="meta">{e(c["venue"])}{". Note: "+e(c["note"]) if c.get("note") else ""}</span></td><td>{e(c["gets_right"])}</td><td>{e(c["misses"])}</td></tr>' for c in C)
    return page("canon.html","Literature review | BUI Working Paper No. 001",f"{len(C)} reviewed works, each with what it gets right and what it misses.",f"""
<div class="frame">
<header class="opener" id="start"><div>
<p class="edition">Working Paper 001 <span>/</span> {MONTH} {YEAR}</p>
<h1>Literature <em>review</em></h1>
<p class="intro">What {len(C)} works tell us about who can afford AI, and what they leave unanswered.</p>
</div>{artwork("canon.html")}</header>
<div class="tools"><a href="wp001.html">Read the paper ↗</a><a href="wp001.html#references">All references</a><a href="data/canon.json" download>Download JSON ↓</a></div>
<section id="prior" class="notes">
<div><h2>Who earns the wage?</h2>
<p>Two subscriptions can cost the same number of dollars and take very different amounts of work to buy. The choice of worker matters just as much as the choice of plan.</p></div>
<div><p><a href="#oh2026localised">TaeHwan Oh</a> compares subscription prices with income per person. <a href="#popescu2026aihours">Lilia-Eliana Popescu-Apreutesei and Mihai-Sorin Iosupescu</a> introduced an earlier comparison in hours of work. Their AI Hours benchmark uses modelled net earnings for a single worker without children at the national average wage in 43 OECD and EU countries.</p>
<p><a href="wp001.html#s3-2">BUI’s figures</a> use median gross pay reported by software developers in 23 countries. They cannot be read as hours of take-home pay or compared directly with AI Hours. BUI also examines <a href="wp001.html#s4-3">which users asked for lower prices</a> within each country.</p>
<p class="note">Literature update, 26 December 2026. The AI Hours entry draws on the SSRN abstract and metadata. All WP001 estimates are unchanged.</p></div></section>
<form class="filter" data-for="canon" hidden>
<label>Search the literature<input name="rows" type="search" placeholder="Author, title or keyword" autocomplete="off"></label>
<output></output>
<button type="reset">Clear search</button>
</form>
<table id="canon" class="sortable">
<thead><tr><th scope="col">Author</th><th scope="col">Year</th><th scope="col">Work</th><th scope="col">Contribution</th><th scope="col">Limitations</th></tr></thead>
<tbody>
{tr}
</tbody>
</table></div>
""",wide=True,js=True)

def audit():
    h=md(read("PUBLIC_AUDIT.md"),tab=3)
    h=re.sub(r"<h2>(.*?)</h2>",lambda m:f'<h2 id="{slug(re.sub(r"<[^>]+>","",m[1]))}">{m[1]}</h2>',h)
    title,body=h.split("</h1>",1)
    body=body.replace('<h2 id="replicate">Replicate</h2>',f'<h2 id="replicate">Replicate</h2><p class="screen">Start with the <a href="{EDITION}">WP001 source code and inputs on GitHub</a>. These are BUI’s own checks. Independent replication is welcome.</p>')
    title=title.replace("Replication audit: ","Replication <em>audit</em><span class=\"colon\">:</span> <span class=\"subtitle\">")
    sections=[(anchor,text.split(" (")[0]) for anchor,text in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',body)]
    return page("audit.html","Audit and replication | BUI Working Paper No. 001","Replication audit of Working Paper No. 001: checks, failures, gaps and the commands to rebuild it.",f"""
<article id="audit" class="frame">
<header class="opener" id="start"><div><p class="edition screen">Methods <span>/</span> {MONTH} {YEAR}</p>
{title}</span></h1></div>{artwork("audit.html")}</header>
<div class="tools screen"><a href="#replicate">Replicate ↓</a><a href="wp001.html">Paper</a><a href="data.html#downloads">Data</a><button type="button" class="print" hidden>Print / PDF</button></div>
<div class="reader">{contents(sections)}<div class="text">{body}</div></div>
</article>
""")

def research_note():
    cases=json.loads(read("scripts","site","note001.json"))
    urls=" · ".join(f'<a href="{escape(doc["url"])}">{escape(doc["month"].split()[0])}</a>'
                    for doc in cases["docs"].values())
    return page("note001.html","Seven correct verdicts from the wrong evidence | BUI",
                "A local model selected evidence for 18 claims about UK inflation. Seven verdicts were correct even though the cited cells were wrong. Data and offline checker included.",
                read("scripts","site","note001.html.in").replace("{{MONTHS}}",urls))

def build(out,film_base=FILM_BASE):
    for d in ("","figures","data","paper"): os.makedirs(os.path.join(out,d),exist_ok=True)
    for n,h in (("index.html",index(film_base)),("wp001.html",paper()),("data.html",data()),("canon.html",canon()),("audit.html",audit()),("note001.html",research_note()),(".nojekyll","")):
        with open(os.path.join(out,n),"w",encoding="utf-8",newline="\n") as f: f.write(h)
    for f in sorted(os.listdir(P("figures"))):
        if f.endswith(".svg"): shutil.copyfile(P("figures",f),os.path.join(out,"figures",f))
    for f,_ in DOWNLOADS: shutil.copyfile(P(*f.split("/")),os.path.join(out,*f.split("/")))
    for f in ("style.css","table.js","compare.js","reader.js","pilot.json","score_pilot.py","note001.json","check_note001.py","cole-1836.jpg",*(a["file"] for a in ART.values())):
        shutil.copyfile(P("scripts","site",f),os.path.join(out,f))
    if film_base:
        for f in ("film.js","for-whom.jpg","for-whom-phone.jpg"):
            shutil.copyfile(P("scripts","site",f),os.path.join(out,f))
if __name__=="__main__":
    build(P("docs")); print("docs/ built:",sum(len(f) for _,_,f in os.walk(P("docs"))),"files")
