"""canon + the data sources the paper cites -> paper/BUI_WP001.bib. Returns {key: reference line}."""
import json, os, re
ALIAS=dict(stackoverflow2026="devpay_so2026",stackoverflow2025="devpay_so2025",stackoverflow2024="devpay_so2024",ilostat2026="macro_ilo_ocu",worldbank2026wdi="wb_all_NY.GDP.PCAP.CD",erapi2026="macro_erapi_all",
 openai2026pricing="price_cg_pricing",openai2026go="price_oa_go",openai2026pro="price_oa_pro",openai2026limits="tok_openai_limits",openai2026api="canonB_p_openai",anthropic2026pricing="canonB_p_anthropic",deepseek2026pricing="canonB_p_deepseek",
 anthropic2026aei="aei_v1",anthropic2025uneven="aei_report_sep25",anthropic2026halfmillion="survey_report2026",anthropic2026transcripts="survey_pub2026",reuters2026genai="usage_reuters",microsoft2026q1="usage_ms_q1",techish2026payers="usage_techish_100m",lds2026nber="usage_nber_lds",
 flores2022="tok_flores",tiktoken2026="tok_tiktoken",petrov2023unfairness="tok_petrov",ahia2023cost="tok_ahia",foroutan2025parity="tok_parity",anthropic2026tokenizer="tok_claude_pricing",
 businesstoday2026india="",openai2026goindia="price_oa_go_india",altman2025losing="canonB_altman",anthropic2025weekly="canonB_weekly",github2026billing="canonB_ghc",steam2020vpn="canonB_steam2020",steam2023usd="canonB_steam",youtube2024vpn="canonB_yt",
 anthropic2026distill="canonB_distill",chinatalk2026tokens="canonB_chinatalk",fool2026margin="canonB_s1fool",fortune2025compute="canonB_fortunecm",cheapregions2026="canonB_asp",cnbc2026openrouter="canonB_cnbc",atom2026="canonB_atom",shadow2026="canonB_shadow",
 prism2024="canonB_prism",goqa2023="canonB_goqa",unsg2025financing="canonA_unsg2025",indiaai2026="canonA_india",brazil2025pbia="canonA_pbia",eurohpc2026="canonA_ehpc",openai2026ipage="canonA_oaipage",worldbank2025factsheet="canonA_wbfact",
 openai2026indiausers="oa_india_weekly",openai2026worldusers="oa_world_weekly",insider2026s1="usage_insider_s1",bitkom2026="usage_bitkom",statcounter2026="usage_sc_platform",anthropic2026plans="price_claude_pricing",msft2026capex="canonB_sec_msft",alphabet2026capex="canonB_sec_goog",meta2026capex="canonB_sec_meta")
for k in ("fool2026margin","insider2026s1"): ALIAS.pop(k,None)     # second-hand readings of the prospectus, replaced by the filing itself
ALIAS.update(anthropic2026prospectus="canonB_s1_424b4",anthropic2026s1a="canonB_s1a2",openai2026impact="usage_oa_impact",openai2026wallet="usage_oa_wallet",techcrunch2026payers="usage_tc_100m",broadbandcommission2018target2="bbc_target2")
esc=lambda s: re.sub(r"([&%$#_])",r"\\\1",s)
def run(ROOT):
    S={s["id"]:s for s in json.load(open(os.path.join(ROOT,"data","sources.json"),encoding="utf-8"))["sources"]}
    C=json.load(open(os.path.join(ROOT,"data","canon.json"),encoding="utf-8")); C=C if isinstance(C,list) else C.get("entries") or C["works"]
    out,ref=[],{}
    for x in C:
        au=x["authors"]; doi=str(x.get("doi_or_arxiv") or "")
        note="" if doi in("","None","NA") else f"  note = {{{esc(doi)}}},\n"
        out.append(f"@misc{{{x['bibkey']},\n  author = {{{' and '.join('{'+a+'}' if (' ' not in a or a.split()[0] in ('World','United','Microsoft')) else a for a in au)}}},\n  title = {{{{{esc(x['title'])}}}}},\n  year = {{{x['year']}}},\n  howpublished = {{{esc(x['venue'])}}},\n{note}  url = {{{x['url']}}}\n}}")
        ref[x["bibkey"]]=f"{', '.join(au)} ({x['year']}). *{x['title']}*. {x['venue']}. <{x['url']}>"
    for k,i in ALIAS.items():
        s=S[i] if i else next(v for v in S.values() if "businesstoday" in v["url"]); d=str(s.get("date_published") or "NA"); y=d[:4] if d[:4].isdigit() else "n.d."
        a=s.get("author_org") or "NA"
        out.append(f"@misc{{{k},\n  author = {{{{{esc(a)}}}}},\n  title = {{{{{esc(s['title'])}}}}},\n  year = {{{y}}},\n  note = {{Accessed {s['accessed']}; {s['source_type']} source}},\n  url = {{{s['url']}}}\n}}")
        ref[k]=f"{a} ({y}). *{s['title']}*. Accessed {s['accessed']}{'; secondary source' if s['source_type'].startswith('sec') else ''}. <{s['url']}>"
    os.makedirs(os.path.join(ROOT,"paper"),exist_ok=True)
    open(os.path.join(ROOT,"paper","BUI_WP001.bib"),"w",encoding="utf-8",newline="\n").write("\n\n".join(out)+"\n")
    return ref
if __name__=="__main__": print(len(run(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),"bib entries")
