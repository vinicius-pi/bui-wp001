"""E7: keyword counts in English public interviews (Anthropic, 187,098 public transcripts, CC BY 4.0). Streams; nothing large is saved."""
import re, json, csv, os, collections, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from extract_survey_all_countries import lines
PAT={"regional_pricing":r"regional(ly)? pric|region[- ]based pric|local(i[sz]ed)? pric|purchasing power|\bppp\b|(price|pricing|cost|subscription)s?[^.]{0,60}(per|by|for|each|different|based on) (each |the |different )?(countr|region)|third[- ]world|developing (countr|nation|world)|poor(er)? (countr|nation)",
"public_provision":r"public (good|utility|infrastructure|service|option)|governments? (should|could|must|needs? to|has to|have to) (provide|fund|subsidi|pay|make|give)|subsidi[sz]|nationali[sz]e|publicly (owned|funded)|united nations|human right|basic right|right to (use |access )?(ai\b|artificial)|universal (basic )?(access|compute)|free (for|to) (everyone|everybody|all\b)",
"ubi":r"universal basic income|\bubi\b|basic income","tax_ai":r"(tax|levy|levies) (on )?(the )?(ai|a\.i\.|robot|token|big tech|tech compan|compan|corporation|rich|billionaire)|(ai|robot|token|wealth) tax"}
_W=r"(third[- ]world|developing|poor(er)?|low(er)?[- ]income|global south)"; _P=r"(pric\w*|cheap\w*|afford\w*|cost\w*|subscription\w*|discount\w*|plans?|fees?|free)"
PAT["regional_pricing_strict"]=(r"(regional|region[- ]based|locali[sz]ed|local|geograph\w*[- ]\w*|country[- ](based|specific|wise)|per[- ]country)[- ]*(currency )?(pric|subscription|plans?\b|rates?\b|discount)"
 r"|(pric\w*|plans?|subscriptions?|cost)[^.?!]{0,40}\b(by|per|based on|according to|depending on|for each|for every|adjusted (to|for))( the| each| your| our)? ?(region|country|countries|location|local|geograph|purchasing|econom)"
 r"|purchasing power parity|\bppp\b|"+_P+r"[^.?!]{0,60}"+_W+r" (countr|nation|econom)\w*|"+_W+r" (countr|nation|econom)\w*[^.?!]{0,60}"+_P)
PAT["public_provision_strict"]=(r"(should|must|needs? to|has to|ought to) be[^.?!]{0,40}(public good|public utility|human right\b|basic right|free (for|to) (everyone|everybody|all\b))"
 r"|\b(as|like) an? (public good|public utility|public option|(basic |fundamental )?(human )?right)\b|right to (use |access )?(ai\b|artificial)|free (for|to) (everyone|everybody|all\b)"
 r"|universal (basic )?(access|compute)|nationali[sz]e|publicly (owned|funded)|governments?[^.?!]{0,40}(subsidi|fund|provide|pay for)[^.?!]{0,40}\bai\b")
PAT={k:re.compile(v,re.I) for k,v in PAT.items()}
N=collections.Counter(); C=collections.Counter(); ex=[]
for l in lines():
    if b'"language": "en"' not in l[:400] and b'"language":"en"' not in l[:400]: continue
    o=json.loads(l)
    lp=int(any("nthropic" in t["question"] and t["path"][-1]=="Lower prices" for t in o["tags"])); c=o.get("country") or "unknown"
    txt="\n".join(t["text"] for t in o["turns"] if t["role"]=="user"); N[(c,lp)]+=1
    for k,p in PAT.items():
        m=p.search(txt)
        if m:
            C[(c,lp,k)]+=1
            if k in ("regional_pricing_strict","public_provision_strict"): ex.append((k,c,lp,o["id"],txt[max(0,m.start()-150):m.end()+150]))
out=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw","survey_governance_keywords.csv")
with open(out,"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["iso2","asks_lower_prices","n_english_interviews"]+list(PAT))
    for (c,lp),n in sorted(N.items()): w.writerow([c,lp,n]+[C[(c,lp,k)] for k in PAT])
if len(sys.argv)>1: json.dump(ex,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False)
print(sum(N.values()),"English interviews;",{k:sum(v for kk,v in C.items() if kk[2]==k) for k in PAT})
