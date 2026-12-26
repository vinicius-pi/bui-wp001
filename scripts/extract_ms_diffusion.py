"""Microsoft AI Diffusion Report Q1 2026, country table, read by word coordinates (plain text extraction shifts
the labels by about two rows, which corrupted a first pass). Needs PyMuPDF. Arg: path to the PDF.
PDF: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/05/Microsoft-AI-Diffusion-Report-2026-Q1.pdf"""
import sys, re, csv, json, os, urllib.request, pymupdf
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw")
wb=json.load(urllib.request.urlopen(urllib.request.Request("https://api.worldbank.org/v2/country?format=json&per_page=400",headers={"User-Agent":"Mozilla/5.0"}),timeout=50))[1]
iso={c["name"].lower():c["id"] for c in wb if c["region"]["value"]!="Aggregates"}
iso.update({"south korea":"KOR","taiwan":"TWN","czech republic":"CZE","bosnia and herzegovina":"BIH","slovak republic":"SVK","turkey":"TUR","egypt":"EGY","cote d'ivoire":"CIV",
 "iran":"IRN","gambia":"GMB","venezuela":"VEN","kyrgyzstan":"KGZ","russia":"RUS","congo":"COG","democratic republic of the congo":"COD","laos":"LAO","syria":"SYR","vietnam":"VNM","yemen":"YEM",
 "french guiana":"GUF","myanmar":"MMR","hong kong":"HKG","palestine":"PSE","macedonia":"MKD","north macedonia":"MKD","swaziland":"SWZ","eswatini":"SWZ","kosovo":"XKX","puerto rico":"PRI","somalia":"SOM"})
rows=[]
for p in pymupdf.open(sys.argv[1]):
    lines={}
    for w in p.get_text("words"): lines.setdefault(round(w[1]),[]).append((w[0],w[4]))
    for y in sorted(lines):
        t=" ".join(x for _,x in sorted(lines[y])); m=re.fullmatch(r"(.+?) ([\d.]+)% ([\d.]+)% ([\d.]+)% (-?[\d.]+)%",t)
        if m and m[1][0].isalpha() and not re.search(r"Global|World|North$|South$",m[1]): rows.append(m.groups())
ok=[r for r in rows if abs(float(r[3])-float(r[2])-float(r[4]))<0.16]
miss=[r[0] for r in rows if r[0].lower() not in iso]
print(len(rows),"rows;",len(ok),"pass the check Q1 2026 - H2 2025 = printed change; unmapped:",miss)
with open(os.path.join(R,"ms_diffusion_all.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["iso3","economy","h1_2025_pct","h2_2025_pct","q1_2026_pct","denominator","source_id"])
    for r in rows: w.writerow([iso.get(r[0].lower(),"NA"),*r[:4],"population aged 15-64","usage_ms_q1"])
