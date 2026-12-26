"""Checks WP-001's Anthropic figures and wording against a local copy of S-1/A No. 2 (10 November 2026). The filing is not in this repo.
Get it in a browser (sec.gov refuses scripts): https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm
  python -I scripts/check_note8.py "<saved .html>" > logs/note8.txt      exit code 0 = every line matches"""
import html, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b=open(sys.argv[1],"rb").read()
try: raw=b.decode("utf-8")
except UnicodeDecodeError: raw=b.decode("cp1252",errors="replace")          # EDGAR pages are cp1252
raw=re.sub(r"(?is)<(script|style)\b.*?</\1>","",raw)
raw=re.sub(r"(?i)</t[dh]>"," | ",raw); raw=re.sub(r"(?i)</tr>","\n",raw)      # one text line per table row
t=re.sub(r"\s*(\|[ \t]*)+"," | ",re.sub(r"[ \t\r]+"," ",html.unescape(re.sub(r"<[^>]+>"," ",raw)).replace("\xa0"," ")))
flat=re.sub(r"[ \t]+"," ",re.sub(r"\s*\n\s*"," ",t.replace("|"," ")))
i=flat.index("Supplemental Operating Expense Information"); j=i+re.search(r"9 ?\. ?Convertible Notes, Revolving Credit",flat[i:]).start(); note=flat[i:j]
h=[m.start() for m in re.finditer(r"8 ?\. ?Supplemental Financial Information",flat[:i])][-1]
print("FILED:",re.search(r"As filed with the Securities and Exchange Commission on [^.]+",flat)[0]); print("NOTE 8 heading precedes the table:",0<i-h<20000); print("\nVERBATIM, Note 8, operating expenses by function:\n"+note+"\n")
ok=True
def check(name,v):
    global ok; ok&=bool(v); print("PASS" if v else "FAIL",name)
check("filed 10 November 2026, Amendment No. 2",re.search(r"Commission on November 10 ?, 2026",flat) and re.search(r"AMENDMENT NO ?\. ?2",flat))
S3="(3) Sales and marketing expenses primarily consist of channel partner costs, marketing and advertising, personnel-related costs, compute and infrastructure costs associated with providing free access to the Company’s intelligence service, and allocated overhead costs."
S1="(1) Substantially all of cost of revenue consists of compute and infrastructure costs associated with customer-serving workloads."
S2="(2) Research and development expenses primarily consist of compute and infrastructure costs associated with model development, research, and internal usage workloads"
sq=lambda s: re.sub(r"\s+","",s)
for n,s in (("free access is under sales and marketing",S3),("cost of revenue is customer-serving compute",S1),("R&D is mostly compute for models, research and internal use",S2)): check(n+": exact sentence in Note 8",sq(s) in sq(note))
check("free access is not in the cost-of-revenue footnote","free access" not in note[note.index("Substantially all"):note.index("Research and development expenses primarily")])
R=json.load(open(os.path.join(ROOT,"data","results.json"),encoding="utf-8"))["anthropic_9m_2026"]; A=R["usd_m"]
def row(label,text,want):                                                 # last two columns: nine months to September 2025, 2026
    for m in re.finditer(re.escape(label)+r"(?: ?\(\d\))?((?: ?\$? ?\(?[\d,]+\)?|(?: ?\$? ?—)){5})",text):
        v=[int(x.replace(",","")) for x in re.findall(r"[\d,]*\d",m[1])]
        if len(v)==5: return check(f"{label}: {v[4]:,} (2025: {v[3]:,})",v[4]==want)
    check(label+": row found",False)
for l,k in (("Cost of revenue","cost_of_revenue"),("Research and development","rnd"),("Sales and marketing","sales_marketing"),("Total operating expenses","opex")): row(l,note,A[k])
for l,k in (("Revenue","revenue"),("Compute and infrastructure","compute"),("Personnel","personnel"),("Sales, marketing, and partnerships","partners"),("Other operating and administrative","other"),("Operating loss","operating_loss"),("Subscription-based","subscription"),("Consumption-based","consumption")): row(l,flat,A[k])
check(f"derived: gross margin {R['gross_margin']:.1%} and {R['gross_margin_9m_2025']:.1%}, after all compute {R['margin_after_all_compute']:.0%}, operating {R['operating_margin']:.1%}, subscriptions {R['subscription_share']:.0%}",
 [round(x,3) for x in (1-4812/33242,1-1796/2545,1-18808/33242,-1260/33242,6936/33242)]==[round(R[k],3) for k in ("gross_margin","gross_margin_9m_2025","margin_after_all_compute","operating_margin","subscription_share")])
print("\nALL PASS" if ok else "\nFAILED"); sys.exit(not ok)
