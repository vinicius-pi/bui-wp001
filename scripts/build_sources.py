"""Merge collector fragments into data/sources.json and data/canon.json."""
import json, glob, os, csv
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); raw=os.path.join(R,"data","raw")
S=[];G=[]
for f in sorted(glob.glob(os.path.join(raw,"sources_*.json"))):
    d=json.load(open(f,encoding="utf-8")); t=os.path.basename(f)[8:-5]
    for s in d["sources"]:
        s=dict(s,collector=t)
        if "<ISO2>" in s["url"]: s["url_template"]=s["url"]; s["url"]=s["url"].replace("<ISO2>","US")
        S.append(s)
    G+=[dict(g,collector=t) for g in d["gaps"]]
have={s["url"] for s in S}
S.append(dict(id="macro_erapi_all",title="Exchange rates, all currencies per USD",author_org="ExchangeRate-API",date_published="2026-12-25",url="https://open.er-api.com/v6/latest/USD",accessed="2026-12-25",source_type="secondary",evidence_level="fetched",used_for="fx_all.csv: conversion of local list prices",key_quote="time_last_update_utc",collector="main"))
for i in ("NY.GDP.PCAP.CD","NY.GDP.PCAP.PP.CD","PA.NUS.GDP.PLI","IT.NET.USER.ZS","SP.POP.1564.TO"):
    S.append(dict(id="wb_all_"+i,title="World Bank WDI "+i+", all economies",author_org="World Bank",date_published="NA",url=f"https://api.worldbank.org/v2/country/all/indicator/{i}?format=json&mrnev=1&per_page=400",accessed="2026-12-25",source_type="primary",evidence_level="fetched",used_for="wb_all.csv",key_quote=i,collector="main"))
for r in csv.DictReader(open(os.path.join(raw,"openai_checkout_all.csv"),encoding="utf-8")):
    if r["source_url"] not in have:
        have.add(r["source_url"]); S.append(dict(id="cfg_"+r["iso2"].lower(),title="ChatGPT checkout pricing config "+r["iso2"],author_org="OpenAI",date_published="NA",url=r["source_url"],accessed="2026-12-25",source_type="primary",evidence_level="fetched",used_for="openai_checkout_all.csv: wide price cross-section",key_quote=f'{r["plan"]} {r["amount"]} {r["currency"]}',collector="main"))
review=json.load(open(os.path.join(raw,"review_update.json"),encoding="utf-8"))
S.extend(review["sources"])
assert len({s["id"] for s in S})==len(S)
with open(os.path.join(R,"data","sources.json"),"w",encoding="utf-8",newline="\r\n") as f:
    json.dump(dict(accessed=max(s["accessed"] for s in S),n_sources=len(S),sources=S,gaps=G),f,indent=1,ensure_ascii=False)
C=[]
for f in ("canon_A.json","canon_B.json"): C+=json.load(open(os.path.join(raw,f),encoding="utf-8"))
C.append(dict(id="usage_cage",bibkey="datta2026whopays",title="Who Pays for AI?",authors=["Nikhil Datta","Peter John Lambert","Patrick Schneider"],year=2026,date="2026-11-05",venue="Warwick Economics Research Papers 1640 / CAGE Working Paper 828",url="https://warwick.ac.uk/fac/soc/economics/research/workingpapers/2026/twerp_1640-datta-et-al.pdf",doi_or_arxiv="NA",category="a",
 key_finding="UK bank and card records, 2022 to mid-2026: paid AI reaches about one in twenty adults; ever-adoption rises from 10.0% (take-home under GBP 1,500 a month) to 18.8% (over GBP 4,000); 70.2% of ChatGPT Go buyers had never paid for AI and 11.9% moved down from a dearer ChatGPT plan.",
 verbatim_quote="The sub-\u00a310 tier thus primarily brought new mobile users into paid AI rather than poaching or cannibalizing existing subscribers.",
 gets_right="Transaction data on who pays, with an income gradient and direct evidence that a cheap tier adds payers more than it cannibalises.",
 misses="One rich country; two thirds of the income gradient is explained by occupation, industry, location and demographics, so income alone is a modest barrier there. Says nothing about countries where the same price is 10 to 40 times larger relative to pay.",evidence_level="fetched"))
DROP={"RudolfDrago2025Curse","mcti2025pbia"}             # one has no empirical content, one is a budget plan (stays in sources.json)
C=[c for c in C if c["bibkey"] not in DROP]
C.extend(review["canon"])
assert len({c["bibkey"] for c in C})==len(C)
with open(os.path.join(R,"data","canon.json"),"w",encoding="utf-8",newline="\r\n") as f:
    json.dump(C,f,indent=1,ensure_ascii=False)
print(len(S),"sources",len({s['url'] for s in S}),"distinct URLs",len(G),"gaps",len(C),"canon entries",{k:sum(c['category']==k for c in C) for k in 'abcde'})
