"""BUI WP001: panel, tests, figures. Deterministic: reads data/raw only, fixed seed, no network except --urls.
  python scripts/run_analysis.py          build data/bui_wp001_panel.csv, data/results.json, figures/*.svg
  python scripts/run_analysis.py --urls   also re-check every URL in data/sources.json (writes data/url_check.csv)"""
import csv, json, os, sys, math, collections
import numpy as np
from scipy import stats
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW=os.path.join(ROOT,"data","raw")
RNG=np.random.default_rng(20261225); H=40*52/12          # 173.3 paid hours a month, an assumption
def rd(f):
    with open(os.path.join(RAW,f),encoding="utf-8") as h: return list(csv.DictReader(h))
def num(x):
    try: v=float(x); return v if math.isfinite(v) else None
    except (TypeError,ValueError): return None
P23="USA GBR DEU SGP IND BRA MEX IDN VNM PAK ARG COL PER TUR NGA ZAF EGY MAR SAU KEN MDG NPL ETH".split()
RES={}
def sp(x,y): return float(stats.spearmanr(x,y).statistic)
def perm(x,y,n=20000):
    r=sp(x,y); rx=stats.rankdata(x); ry=stats.rankdata(y); rx=(rx-rx.mean())/rx.std(); ry=(ry-ry.mean())/ry.std()
    d=RNG.permuted(np.tile(ry,(n,1)),axis=1)@rx/len(rx); return r,float((1+np.sum(np.abs(d)>=abs(r)-1e-12))/(n+1))
def partial(x,y,z):
    a,b,c=sp(x,y),sp(x,z),sp(y,z); return (a-b*c)/math.sqrt((1-b*b)*(1-c*c))
def pt(r,n): return float(2*stats.t.sf(abs(r)*math.sqrt((n-3)/(1-r*r)),n-3))      # t approximation, one covariate
def loo(x,y):
    x,y=np.array(x),np.array(y); v=[sp(np.delete(x,i),np.delete(y,i)) for i in range(len(x))]; return min(v),max(v)
def ols(y,X,names,w=None):
    X=np.column_stack([np.ones(len(y))]+X); y=np.asarray(y,float); W=np.ones(len(y)) if w is None else np.asarray(w,float)
    A=np.linalg.inv((X*W[:,None]).T@X); b=A@((X*W[:,None]).T@y); e=y-X@b; n,k=X.shape
    V=A@((X*(W*e)[:,None]).T@(X*(W*e)[:,None]))@A*n/(n-k); se=np.sqrt(np.diag(V))
    yb=np.average(y,weights=W); r2=1-np.sum(W*e**2)/np.sum(W*(y-yb)**2)
    return {"n":n,"r2":float(r2),**{m:{"b":float(b[i]),"se":float(se[i]),"p":float(2*stats.t.sf(abs(b[i]/se[i]),n-k))} for i,m in enumerate(["const"]+names)}}

# ---------- inputs ----------
fx={r["currency"]:float(r["lcu_per_usd"]) for r in rd("fx_all.csv")}
wb=collections.defaultdict(dict)
for r in rd("wb_all.csv"): wb[r["iso3"]][r["variable"]]=(float(r["value"]),r["year"])
W=lambda c,v: wb.get(c,{}).get(v,(None,None))[0]
story={r["iso3"]:r for r in rd("survey_story_all_countries.csv")}; iso2={r["iso2"]:r["iso3"] for r in story.values()}
co=collections.defaultdict(dict)
for r in rd("openai_checkout_all.csv"): co[r["iso3"]][r["plan"]]=r
vat={}
for r in rd("vat.csv"):
    v=num(r["standard_vat_gst_rate_pct"] if "standard_vat_gst_rate_pct" in r else list(r.values())[2])
    t=r.get("tax_name",""); yes=r["applies_to_foreign_b2c_digital_services"]=="yes"
    if yes and r["iso3"] not in vat and any(k in t for k in ("VAT","GST","IVA","IGV","KDV","TVA","PPN")) : vat[r["iso3"]]=v
def price(c,plan):
    """(list price in USD as displayed, checkout price incl. tax the vendor's config states, price incl. statutory VAT if config omits it)"""
    r=co.get(c,{}).get(plan)
    if not r: return None,None,None
    p=float(r["amount"])/fx[r["currency"]]; t=num(r["tax_percent"])
    if r["tax_flag"]=="inclusive": return p,p,p
    chk=p*(1+(t or 0)/100); stat=chk if t else p*(1+(vat.get(c) or 0)/100)
    return p,chk,stat
pay={}
for r in rd("dev_wages.csv"):
    if r["year"]=="2024-2026": pay.setdefault(r["iso3"],{})[r["stat"]]=float(r["value"]); pay[r["iso3"]]["n"]=int(r["n"])
ilo={}
for r in rd("wages_ilo.csv"):
    v=num(r["value"])
    if r["currency_or_unit"]=="USD" and v and r["sex"]=="total": ilo.setdefault(r["iso3"],{})[r["occupation_or_total"]]=(v,r["year"])
ilo.pop("MDG",None)                                     # ILO value (USD 0.17 a month) contradicts the statutory minimum: excluded
aei={r["iso3"]:r for r in rd("aei_all_countries.csv")}
ms={r["iso3"]:float(r["q1_2026_pct"]) for r in rd("ms_diffusion_all.csv")}
sv=collections.defaultdict(dict)
for r in rd("survey_country.csv"):
    if "[level=region]" not in r["metric"]: sv[r["iso3"]][r["metric"]]=(num(r["value"]),r["n_respondents"])
uc=collections.defaultdict(dict)
for r in rd("usage_country.csv"): uc[r["iso3"]][(r["metric"],r["date"])]=num(r["value"])
dv=collections.defaultdict(dict)
for r in rd("dev_ai_use.csv"):
    if r["year"]=="2026": dv[r["iso3"]][r["metric"]]=(float(r["value_pct"]),int(r["n"]))
cells=collections.defaultdict(lambda:collections.Counter()); npub=collections.Counter()
for r in rd("survey_all_countries_cells.csv"):
    c=iso2.get(r["iso2"]); n=int(r["people"])
    if c: cells[c][tuple(int(r[k]) for k in ("used_ai_for_software","asks_lower_prices","asks_raise_limits","asks_safer"))]+=n; npub[c]+=n
LANG={"USA":"English","GBR":"English","SGP":"English","KEN":"Swahili","IND":"Hindi","NGA":"Hausa","ZAF":"Zulu","MDG":"Malagasy","DEU":"German","BRA":"Portuguese","MEX":"Spanish","ARG":"Spanish","COL":"Spanish","PER":"Spanish",
 "IDN":"Indonesian","VNM":"Vietnamese","PAK":"Urdu","TUR":"Turkish","EGY":"Arabic","MAR":"Arabic","SAU":"Arabic","NPL":"Nepali","ETH":"Amharic"}
tok={}
for r in rd("tokenizer.csv"):
    if r["text_source"].startswith("flores") and "asserved" not in r["text_source"]: tok[(r["language"],r["encoding"])]=float(r["ratio_to_english"])
claude={}; gem={}
for r in rd("prices.csv"):
    v=num(r["local_price"])
    if v is None: continue
    if r["plan"]=="Claude Pro" and r["channel"]=="app_store_ios" and r["period"]=="month": claude[r["iso3"]]=v/fx[r["currency"]]
    if r["channel"]=="web" and r["period"]=="month" and r["plan"] in ("Google AI Plus","Google AI Pro"): gem[(r["iso3"],r["plan"])]=v/fx[r["currency"]]

# ---------- panel ----------
panel=[]
for c in P23:
    d={"iso3":c,"country":story[c]["country"],"group":"benchmark" if c in ("USA","GBR","DEU","SGP") else "emerging_or_low_income"}
    d["gdp_pc_nominal_usd"]=W(c,"gdp_pc_usd"); d["gdp_pc_ppp_intl"]=W(c,"gdp_pc_ppp"); d["gdp_year"]=wb[c]["gdp_pc_usd"][1]; pli=W(c,"price_level_us100"); d["price_level_us100"]=pli
    y=pay[c]; d["dev_wage_year_gross_nominal_usd"]=y["median"]; m=y["median"]/12
    d["dev_wage_month_gross_nominal_usd"]=m; d["dev_wage_month_gross_ppp_intl"]=m*100/pli; d["dev_wage_month_net"]="NA"; d["dev_wage_n_2024_2026"]=y["n"]; d["dev_wage_flag"]="n<30" if y["n"]<30 else "ok"
    i=ilo.get(c,{}).get("ISCO-08 2 Professionals"); d["professional_wage_month_gross_nominal_usd"]=i[0] if i else None; d["professional_wage_year"]=i[1] if i else None
    d["professional_wage_basis"]="median full-time residents" if c=="SGP" else ("mean employees" if i else None)
    for pl,k in (("ChatGPT Go","go"),("ChatGPT Plus","plus"),("ChatGPT Pro 100","pro100"),("ChatGPT Pro 200","pro200"),("ChatGPT Pro 500","pro500")):
        l,ck,s=price(c,pl); d[k+"_list_usd"]=l; d[k+"_checkout_usd"]=ck; d[k+"_statutory_tax_usd"]=s
    r=co[c]["ChatGPT Plus"]; d["plus_currency"]=r["currency"]; d["plus_tax_flag"]=r["tax_flag"]; d["plus_vendor_tax_pct"]=num(r["tax_percent"]); d["statutory_vat_pct"]=vat.get(c)
    d["claude_pro_ios_usd"]=claude.get(c); d["google_ai_plus_web_usd"]=gem.get((c,"Google AI Plus")); d["google_ai_pro_web_usd"]=gem.get((c,"Google AI Pro"))
    d["pwr_plus_dev_pct"]=100*d["plus_checkout_usd"]/m; d["pwr_pro100_dev_pct"]=100*d["pro100_checkout_usd"]/m; d["pwr_pro200_dev_pct"]=100*d["pro200_checkout_usd"]/m; d["pwr_pro500_dev_pct"]=100*d["pro500_checkout_usd"]/m; d["pwr_go_dev_pct"]=100*d["go_checkout_usd"]/m
    d["plus_hours_of_dev_work"]=d["plus_checkout_usd"]/(m/H); d["pro200_hours_of_dev_work"]=d["pro200_checkout_usd"]/(m/H)
    d["pwr_plus_professional_pct"]=100*d["plus_checkout_usd"]/i[0] if i else None
    d["plus_pct_monthly_gdp_pc"]=100*d["plus_checkout_usd"]/(d["gdp_pc_nominal_usd"]/12)
    a=aei.get(c); d["claude_usage_index_2026_10"]=num(a["usage_per_capita_index"]) if a else None; d["claude_coding_share_pct_2026_10"]=num(a["soc_computer_math_pct"]) if a else None
    d["claude_usage_share_pct_2026_10"]=num(a["usage_pct"]) if a else None
    d["ai_users_pct_age15_64_2026q1"]=ms.get(c); d["pop_15_64"]=W(c,"pop_15_64"); d["internet_users_pct"]=W(c,"internet_pct"); d["desktop_pageview_pct_2026_09"]=uc[c].get(("sc_platform_share_desktop","2026-09"))
    s=story[c]; n=int(s["n_interviews"]); d["survey_n_interviews"]=n; d["survey_safer_pct"]=100*int(s["safer_people"])/n; d["survey_access_pct"]=sv[c]["ask_anthropic: Improve access to it"][0]
    d["survey_mainly_cost_pct"]=num(s["cost_main_share_pct"]); d["public_n_interviews"]=npub[c]
    low=sum(v for k,v in cells[c].items() if k[1]); d["public_lower_prices_pct"]=100*low/npub[c]; d["public_raise_limits_pct"]=100*sum(v for k,v in cells[c].items() if k[2])/npub[c]
    d["dev_any_chinese_llm_pct"],d["dev_any_chinese_llm_n"]=dv[c].get("llm_vendor_any_chinese",(None,None)); d["dev_switched_for_cost_pct"],d["dev_switched_for_cost_n"]=dv[c].get("switched_tool_mainly_for_cost",(None,None))
    d["main_local_language_for_tokens"]=LANG[c]; d["tokens_vs_english_o200k"]=tok[(LANG[c],"o200k_base")]; d["tokens_vs_english_cl100k"]=tok[(LANG[c],"cl100k_base")]
    d["paid_personally_pct_adults_2026"]=uc[c].get(("genai_paid_personally","2026-08/09"))
    panel.append(d)
with open(os.path.join(ROOT,"data","bui_wp001_panel.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(panel[0].keys())
    for d in panel: w.writerow(["NA" if v is None else round(v,4) if isinstance(v,float) else v for v in d.values()])
D={d["iso3"]:d for d in panel}

# ---------- sanity checks ----------
def check(name,ok): 
    RES.setdefault("sanity",{})[name]=bool(ok)
    if not ok: print("SANITY FAIL:",name)
check("23 countries",len(panel)==23 and len(set(D))==23)
check("US dev wage above every emerging-market wage",all(D["USA"]["dev_wage_year_gross_nominal_usd"]>d["dev_wage_year_gross_nominal_usd"] for d in panel if d["group"]!="benchmark"))
check("Plus pre-tax list price within USD 12-35",all(12<d["plus_list_usd"]<35 for d in panel))
check("Go < Plus < Pro 200 < Pro 500",all(d["go_checkout_usd"]<d["plus_checkout_usd"]<d["pro200_checkout_usd"]<d["pro500_checkout_usd"] for d in panel))
check("shares in 0-100",all(0<=d[k]<=100 for d in panel for k in d if k.endswith("_pct") and k.startswith(("survey","public","claude_usage_share")) and d[k] is not None))
check("collector price file agrees with checkout file",all(abs(float(r["local_price"])-float(co[r["iso3"]][r["plan"]]["amount"]))<1e-6 for r in rd("prices.csv") if r["vendor"]=="OpenAI" and r["channel"]=="web"))
check("public subset counts reproduce collector's tabulation",all(abs(D[c]["public_lower_prices_pct"]-sv[c]["pub_from_anthropic: Improve access to it > Lower prices"][0])<0.6 for c in P23 if sv[c].get("pub_from_anthropic: Improve access to it > Lower prices",(None,))[0] is not None))
check("Microsoft UK, US and Singapore values match the page image",(ms["GBR"],ms["USA"],ms["SGP"])==(42.2,31.3,63.4))

# ---------- pre-specified tests ----------
def col(k,cs): return [D[c][k] for c in cs]
HY=[("H1","claude_usage_index_2026_10",-1),("H2","survey_mainly_cost_pct",1),("H3","survey_safer_pct",-1),("H4","claude_coding_share_pct_2026_10",1)]
T=[]
for h,k,sg in HY:
    cs=[c for c in P23 if D[c][k] is not None]; x=col("pwr_plus_dev_pct",cs); y=col(k,cs); g=np.log(col("gdp_pc_nominal_usd",cs))
    r,p=perm(x,y); rg,pg=perm(g,y); ok=[c for c in cs if D[c]["dev_wage_n_2024_2026"]>=30]
    lo,hi=loo(x,y)
    T.append(dict(id=h,outcome=k,expected_sign=sg,n=len(cs),rho=r,p=p,loo_min=lo,loo_max=hi,partial_given_gdp=partial(x,y,g),p_partial=pt(partial(x,y,g),len(cs)),rho_gdp=rg,p_gdp=pg,partial_gdp_given_pwr=partial(g,y,x),n_wage30=len(ok),rho_wage30=sp(col("pwr_plus_dev_pct",ok),col(k,ok))))
o=np.argsort([t["p"] for t in T]); m=0
for j,i in enumerate(o): m=max(m,min(1,(4-j)*T[i]["p"])); T[i]["p_holm"]=m
RES["prespecified"]=T; RES["rho_pwr_vs_gdp"]=sp(col("pwr_plus_dev_pct",P23),np.log(col("gdp_pc_nominal_usd",P23)))
cs=[c for c in P23 if D[c]["survey_access_pct"] is not None]; r,p=perm(col("pwr_plus_dev_pct",cs),col("survey_access_pct",cs)); RES["H2_alt_access"]=dict(n=len(cs),rho=r,p=p)
r,p=perm(col("pwr_plus_dev_pct",P23),col("public_lower_prices_pct",P23)); RES["H2_alt_lower_prices_public"]=dict(n=23,rho=r,p=p)
cs=[c for c in P23 if D[c]["professional_wage_month_gross_nominal_usd"]]
RES["professional_wage_version"]={h:dict(n=len(q),rho=sp(col("pwr_plus_professional_pct",q),col(k,q))) for h,k,_ in HY for q in [[c for c in cs if D[c][k] is not None]]}
RES["rho_dev_vs_professional_wage"]=dict(n=len(cs),rho=sp(col("dev_wage_month_gross_nominal_usd",cs),col("professional_wage_month_gross_nominal_usd",cs)))

# ---------- exploratory: wide cross-section ----------
SO={"Czech Republic":"CZE","Republic of Korea":"KOR","Republic of Moldova":"MDA","Republic of North Macedonia":"MKD","United Arab Emirates":"ARE","United Kingdom of Great Britain and Northern Ireland":"GBR","United States of America":"USA","Viet Nam":"VNM"}
nm={r["country"]:c for c,r in story.items()}; wage={}; dsw={}
for r in rd("dev_all_countries.csv"):
    c=SO.get(r["country_so"]) or nm.get(r["country_so"])
    if c and num(r["median_pay_usd_year_gross"]) and int(r["n_pay_2024_2026"])>=10: wage[c]=float(r["median_pay_usd_year_gross"])/12
    if c: dsw[c]=[int(r[k]) for k in ("n_vendor_2026","any_chinese_vendor","n_switch_2026","switched_for_cost")]
allc=[c for c in story if W(c,"gdp_pc_usd") and price(c,"ChatGPT Plus")[1]]
lg=lambda c: math.log(W(c,"gdp_pc_usd")); lp=lambda c,pl="ChatGPT Plus": math.log(price(c,pl)[1])
RES["wide_n"]=len(allc)
RES["price_income_elasticity"]={}
for pl in ("ChatGPT Go","ChatGPT Plus","ChatGPT Pro 100","ChatGPT Pro 200","ChatGPT Pro 500"):
    q=[c for c in allc if pl in co[c]]; e=ols([math.log(price(c,pl)[0]) for c in q],[np.array([lg(c) for c in q])],["ln_gdp"]); v=np.array([price(c,pl)[0] for c in q])
    RES["price_income_elasticity"][pl]=dict(n=len(q),elasticity=e["ln_gdp"]["b"],se=e["ln_gdp"]["se"],min_usd=float(v.min()),median_usd=float(np.median(v)),max_usd=float(v.max()),n_usd_priced=sum(co[c][pl]["currency"]=="USD" for c in q))
# 2% line on monthly GDP per head: an analogue of Broadband Commission Target 2, which divides by monthly GNI per capita
RES["two_percent_line"]={pl:dict(countries=len(v),above_2pct=sum(x>2 for x in v),median_pct=float(np.median(v)),denominator="monthly GDP per head (analogue; ITU/Broadband Commission Target 2 uses monthly GNI per capita)") for pl in ("ChatGPT Go","ChatGPT Plus","ChatGPT Pro 200") for v in [[100*price(c,pl)[1]/(W(c,"gdp_pc_usd")/12) for c in allc if pl in co[c] and price(c,pl)[1]]]}
q=[c for c in allc if num(story[c]["cost_main_share_pct"])]; y=[num(story[c]["cost_main_share_pct"]) for c in q]
E={}; g=np.array([lg(c) for c in q]); p1=np.array([lp(c) for c in q]); p2=np.array([lp(c,"ChatGPT Go") for c in q]); n=[int(story[c]["n_interviews"]) for c in q]
E["gdp"]=ols(y,[g],["ln_gdp"]); E["gdp_plus"]=ols(y,[g,p1],["ln_gdp","ln_plus_price"]); E["gdp_go"]=ols(y,[g,p2],["ln_gdp","ln_go_price"]); E["gdp_plus_weighted"]=ols(y,[g,p1],["ln_gdp","ln_plus_price"],n)
RES["E1_cost_share"]=E
qw=[c for c in q if c in wage]; y=[num(story[c]["cost_main_share_pct"]) for c in qw]; g=np.array([lg(c) for c in qw]); w_=np.array([math.log(100*price(c,"ChatGPT Plus")[1]/wage[c]) for c in qw])
RES["E1b_cost_share_skilled_wage"]=dict(both=ols(y,[g,w_],["ln_gdp","ln_pwr_dev"]),pwr_only=ols(y,[w_],["ln_pwr_dev"]),gdp_only=ols(y,[g],["ln_gdp"]))
# E4 wide versions
E4={}
S=lambda c: 100*int(story[c]["safer_people"])/int(story[c]["n_interviews"]) if num(story[c]["safer_people"]) is not None else None
OUT={"H1":lambda c: num(aei.get(c,{}).get("usage_per_capita_index")),"H2":lambda c: num(story[c]["cost_main_share_pct"]),"H3":S,"H4":lambda c: num(aei.get(c,{}).get("soc_computer_math_pct"))}
for h,f in OUT.items():
    q=[c for c in allc if f(c) is not None]; g=[lg(c) for c in q]; x=[price(c,"ChatGPT Plus")[1]/(W(c,"gdp_pc_usd")/12) for c in q]; r,p=perm(x,[f(c) for c in q],5000)
    qw=[c for c in q if c in wage]; xw=[price(c,"ChatGPT Plus")[1]/wage[c] for c in qw]; yw=[f(c) for c in qw]; gw=[lg(c) for c in qw]; rw,pw=perm(xw,yw,5000)
    E4[h]=dict(n=len(q),rho_price_to_gdp=r,p=p,rho_gdp=sp(g,[f(c) for c in q]),n_wage=len(qw),rho_pwr_dev=rw,p_pwr_dev=pw,rho_gdp_same=sp(gw,yw),partial_pwr_given_gdp=partial(xw,yw,gw),p_partial=pt(partial(xw,yw,gw),len(qw)),partial_gdp_given_pwr=partial(gw,yw,xw))
RES["E4_wide"]=E4
q=[c for c in allc if OUT["H1"](c)]; e=ols([math.log(OUT["H1"](c)) for c in q],[np.array([lg(c) for c in q])],["ln_gdp"]); RES["usage_income_elasticity"]=e
# ---------- exploratory: individual level (187k public interviews) ----------
def mh(ex,out,cs=None):
    """Mantel-Haenszel over countries: risk difference (pp) and odds ratio of `out` for ex=1 v ex=0"""
    num_=den=v=R_=S_=0; A=[0]*4; rbg=[0,0,0]
    pos=k=0
    for c,t in cells.items():
        if cs and c not in cs: continue
        a=sum(n for kk,n in t.items() if kk[ex] and kk[out]); n1=sum(n for kk,n in t.items() if kk[ex]); b=n1-a
        cc=sum(n for kk,n in t.items() if not kk[ex] and kk[out]); n0=sum(n for kk,n in t.items() if not kk[ex]); d=n0-cc; N=n1+n0
        if not n1 or not n0: continue
        A[0]+=a;A[1]+=n1;A[2]+=cc;A[3]+=n0
        w=n1*n0/N; num_+=w*(a/n1-cc/n0); den+=w; v+=w*w*(a*b/n1**3+cc*d/n0**3)
        r,s=a*d/N,b*cc/N; R_+=r; S_+=s; pp,qq=(a+d)/N,(b+cc)/N; rbg[0]+=pp*r; rbg[1]+=pp*s+qq*r; rbg[2]+=qq*s
        if n1>=30 and n0>=30: k+=1; pos+=(a/n1>cc/n0)
    lo=math.log(R_/S_); se=math.sqrt(rbg[0]/(2*R_**2)+rbg[1]/(2*R_*S_)+rbg[2]/(2*S_**2))
    return dict(n=A[1]+A[3],raw_exposed_pct=100*A[0]/A[1],raw_unexposed_pct=100*A[2]/A[3],mh_rd_pp=100*num_/den,rd_se_pp=100*math.sqrt(v)/den,mh_or=math.exp(lo),or_lo=math.exp(lo-1.96*se),or_hi=math.exp(lo+1.96*se),countries_30plus=k,countries_positive=pos)
EM=[c for c in cells if W(c,"gdp_pc_usd") and W(c,"gdp_pc_usd")<13000]; RI=[c for c in cells if W(c,"gdp_pc_usd") and W(c,"gdp_pc_usd")>=13000]
RES["E2_builders_lower_prices"]=dict(all=mh(0,1),gdp_pc_below_13k=mh(0,1,set(EM)),gdp_pc_13k_plus=mh(0,1,set(RI)))
RES["E2b_builders_raise_limits"]=mh(0,2); RES["E2c_builders_safer"]=mh(0,3); RES["E3_lower_prices_vs_safer"]=mh(1,3); RES["E3_benchmark_raise_limits_vs_safer"]=mh(2,3)
RES["E3_lower_prices_vs_safer_by_income"]=dict(below_13k=mh(1,3,set(EM)),above_13k=mh(1,3,set(RI)))
# ---------- exploratory: change over 12 months ----------
mon=collections.defaultdict(dict)
for r in rd("aei_country.csv"):
    if r["release"]=="v1.0" and r["metric"]=="usage_per_capita_index": mon[r["iso3"]][r["data_window_start"][:7]]=float(r["value"])
q=[c for c in P23 if c in mon and mon[c].get("2025-10") and mon[c].get("2026-10")]; ch=[math.log(mon[c]["2026-10"]/mon[c]["2025-10"]) for c in q]; r,p=perm(col("pwr_plus_dev_pct",q),ch)
RES["E5_change"]=dict(n=len(q),rho_pwr_vs_log_change=r,p=p,change_pct={c:100*(math.exp(v)-1) for c,v in zip(q,ch)},series={c:mon[c] for c in ("BRA","IND","USA","NGA")})
pre=[mon["IND"][k] for k in ("2026-04","2026-05","2026-06")]; post=[mon["IND"][k] for k in ("2026-08","2026-09","2026-10")]; RES["india_rupee_price_july_2026"]=dict(pre_mean=float(np.mean(pre)),post_mean=float(np.mean(post)))
cod=collections.defaultdict(dict)
for r in rd("aei_country.csv"):
    if r["release"]=="v1.0" and r["metric"]=="soc_computer_math_pct" and num(r["value"]) is not None: cod[r["data_window_start"][:7]][r["iso3"]]=float(r["value"])
RES["E8_coding_over_time"]={m:dict(n=len(q),rho=sp(col("pwr_plus_dev_pct",q),[cod[m][c] for c in q]),IND=cod[m].get("IND"),USA=cod[m].get("USA"),BRA=cod[m].get("BRA")) for m in sorted(cod) for q in [[c for c in P23 if c in cod[m]]] if len(q)>=15}
_m=[m for m in sorted(cod) if "2025-10"<=m<="2026-09"]; _q=[c for c in P23 if all(c in cod[m] for m in _m)]
_v=[sum(cod[m][c] for m in _m)/len(_m) for c in _q]; _a,_b=col("pwr_plus_dev_pct",_q),[math.log(D[c]["gdp_pc_nominal_usd"]) for c in _q]
_p=partial(_v,_a,_b); RES["E8_coding_12m_to_sep_2026"]=dict(n=len(_q),rho=sp(_v,_a),rho_gdp=sp(_v,_b),partial_given_gdp=_p[0] if isinstance(_p,(tuple,list)) else _p,p_partial=_p[1] if isinstance(_p,(tuple,list)) else None)
_r=[v["rho"] for m,v in RES["E8_coding_over_time"].items() if "2024-12"<=m<="2026-09"]; RES["E8_range"]=dict(lo=min(_r),hi=max(_r))
# ---------- exploratory: Chinese vendors and cost switching among developers ----------
for nme,i,j in (("chinese_vendor",0,1),("switched_for_cost",2,3)):
    q=[c for c in allc if c in dsw and c in wage and dsw[c][i]>=25]; x=[price(c,"ChatGPT Plus")[1]/wage[c] for c in q]; y=[dsw[c][j]/dsw[c][i] for c in q]; r,p=perm(x,y,5000); hi=[c for c in q if price(c,"ChatGPT Plus")[1]/wage[c]>=.01]; lo=[c for c in q if c not in hi]
    pool=lambda s:(100*sum(dsw[c][j] for c in s)/sum(dsw[c][i] for c in s),sum(dsw[c][i] for c in s))
    RES["E6_"+nme]=dict(n_countries=len(q),rho=r,p=p,partial_given_gdp=partial(x,y,[lg(c) for c in q]),p_partial=pt(partial(x,y,[lg(c) for c in q]),len(q)),rho_gdp=sp([lg(c) for c in q],y),partial_gdp_given_pwr=partial([lg(c) for c in q],y,x),pooled_pct_pwr_ge_1pct=pool(hi)[0],n_high=pool(hi)[1],pooled_pct_pwr_lt_1pct=pool(lo)[0],n_low=pool(lo)[1],n_countries_high=len(hi),india_answers=dsw["IND"][i])
def partial_many(x,y,Z):
    """rank partial correlation of x and y given the columns in Z, with a t p-value"""
    rk=lambda v: stats.rankdata(v); X=np.column_stack([np.ones(len(x))]+[rk(z) for z in Z]); res=lambda v: rk(v)-X@np.linalg.lstsq(X,rk(v),rcond=None)[0]
    a,b=res(x),res(y); c=float(a@b/math.sqrt(a@a*(b@b))); d=len(x)-2-len(Z); return c,float(2*stats.t.sf(abs(c)*math.sqrt(d/(1-c*c)),d))
q=[c for c in allc if c in dsw and c in wage and dsw[c][0]>=25]; _g=[lg(c) for c in q]; _w=[wage[c] for c in q]; _p=[price(c,"ChatGPT Plus")[1] for c in q]; _y=[dsw[c][1]/dsw[c][0] for c in q]
_r=partial_many([a/b for a,b in zip(_p,_w)],_y,[_g]); _i=partial_many([1/v for v in _w],_y,[_g]); _pp=partial_many(_p,_y,[_g,_w])
RES["E6_decomposition"]=dict(n=len(q),ratio_given_income=_r[0],p_ratio_given_income=_r[1],inverse_pay_given_income=_i[0],p_inverse_pay_given_income=_i[1],
 price_given_income_and_pay=_pp[0],p_price_given_income_and_pay=_pp[1],rank_corr_ratio_vs_inverse_pay=sp([a/b for a,b in zip(_p,_w)],[1/v for v in _w]))
# ---------- bounds on paid conversion ----------
SUP={r["iso3"] for r in rd("openai_supported.csv")}
users={c:ms[c]/100*W(c,"pop_15_64") for c in ms if c in SUP and W(c,"pop_15_64") and W(c,"gdp_pc_usd")}; tot=sum(users.values())
PAY,WAU=100e6,1.2e9; avg=PAY/WAU; avg_hi=120e6/WAU                         # OpenAI to reporters, 2 Dec 2026: >100M payers (consumer and business together), 1.2B weekly users; 120M = its "more than nine in 10 use our products for free"
B={}
for c in P23:
    richer=sum(u for k,u in users.items() if W(k,"gdp_pc_usd")>=W(c,"gdp_pc_usd")); 
    B[c]=dict(users_m=users[c]/1e6,share_of_users_at_or_above_income=richer/tot,upper_no_assumption=min(1,avg/(users[c]/tot)),upper_monotone=min(1,avg/(richer/tot)),upper_monotone_120m=min(1,avg_hi/(richer/tot)),payers_upper_monotone_m=min(1,avg/(richer/tot))*users[c]/tot*WAU/1e6)
_i=.11; _rest=tot-users["IND"]; _ri=sum(v for k,v in users.items() if k!="IND" and W(k,"gdp_pc_usd") and W(k,"gdp_pc_usd")>=W("IND","gdp_pc_usd"))/_rest*(1-_i)+_i
RES["bounds_india_11pct"]=dict(upper_no_assumption=avg/_i,upper_monotone=avg/_ri,india_share_used=users["IND"]/tot)      # sensitivity: India = 11% of users (100M of 900M reported, Feb 2026)
RES["bounds"]=dict(global_average=avg,global_average_120m=avg_hi,economies=len(users),users_total_m=tot/1e6,by_country=B)
RY={r["iso3"]:float(r["value"]) for r in rd("usage_country.csv") if r["metric"]=="genai_paid_personally"}
RES["reuters"]={c:dict(paid_pct_adults=v,plus_pct_monthly_gdp_pc=100*price(c,"ChatGPT Plus")[1]/(W(c,"gdp_pc_usd")/12)) for c,v in RY.items()}; RES["reuters_rho_income"]=dict(n=len(RY),rho=sp([W(c,"gdp_pc_usd") for c in RY],list(RY.values())))
# ---------- pricing counterfactual arithmetic ----------
f_new,f_down=.702,.119                                    # UK ChatGPT Go buyers: never paid before; moved down from a dearer plan (Datta et al. 2026)
cf={}
for c in ("USA","GBR","IND","BRA","NGA"):
    G,L=D[c]["go_list_usd"],D[c]["plus_list_usd"]; t=lambda k: (num(co[c][k]["tax_percent"]) or 0)/100 if co[c][k]["tax_flag"]=="inclusive" else 0
    G/=1+t("ChatGPT Go"); L/=1+t("ChatGPT Plus"); cf[c]=dict(go_net=G,plus_net=L,revenue_per_100_go_buyers=(f_new+(1-f_new-f_down))*100*G,lost_from_downgrades=f_down*100*(L-G),breakeven_downgrade_share=G/L)
for c,v in cf.items():
    v["max_serving_cost_usd"]=v["go_net"]-f_down/(1-f_down)*(v["plus_net"]-v["go_net"])
    for m,k in (("Claude Sonnet 5.6","sonnet"),("gpt-6.3-astra (standard, short context)","astra"),("gpt-6-luna (standard, short context)","luna")): v["mtok_uncached_"+k]=v["max_serving_cost_usd"]/{r["model"]:float(r["input_usd_mtok"]) for r in rd("api_prices.csv")}[m]
RES["cannibalisation"]=cf
RES["scale"]=dict(plus_subscription_years_from_3bn_m=3e9/240/1e6,india_gpu_hour_usd=65/fx["INR"],india_gpu_hours_per_plus_month=1999/65,brazil_pbia_usd_bn=23.03/fx["BRL"],india_mission_usd_bn=103/fx["INR"],nigeria_sub_per_year_usd=12*D["NGA"]["plus_checkout_usd"])
api={r["model"]:(float(r["input_usd_mtok"]),float(r["output_usd_mtok"]),num(r["cached_input"])) for r in rd("api_prices.csv")}; RES["api_prices"]=api
TASK=2.0e6; RES["agentic_task"]={}                        # mean tokens per agentic coding task (Bai et al. 2026)
for mdl in ("Claude Opus 5.6","Claude Sonnet 5.6","gpt-6.2-sol (standard, short context)","DeepSeek-V4.1-Flash (off-peak)"):
    i,_,ca=api[mdl]; RES["agentic_task"][mdl]=dict(usd_all_cached=TASK/1e6*ca,usd_all_uncached_input=TASK/1e6*i,hours={c:[TASK/1e6*ca/(D[c]["dev_wage_month_gross_nominal_usd"]/H),TASK/1e6*i/(D[c]["dev_wage_month_gross_nominal_usd"]/H)] for c in ("USA","BRA","IND","NGA")})
q=[c for c in P23 if D[c]["claude_coding_share_pct_2026_10"]]; RES["coding_vs_desktop"]=dict(n=len(q),rho=sp(col("desktop_pageview_pct_2026_09",q),col("claude_coding_share_pct_2026_10",q))); _rr=RES["reuters_rho_income"]; _rr["p"]=float(2*stats.t.sf(abs(_rr["rho"])*math.sqrt((_rr["n"]-2)/(1-_rr["rho"]**2)),_rr["n"]-2)); RES["pwr_vs_desktop"]=dict(n=23,rho=sp(col("pwr_plus_dev_pct",P23),col("desktop_pageview_pct_2026_09",P23)))
BC={}
for c in P23:
    a=lambda b,m=None: sum(n for k,n in cells[c].items() if k[0]==b and (m is None or k[1])); BC[c]=dict(n_builders=a(1),n_others=a(0),builders_pct=100*a(1,1)/a(1),others_pct=100*a(0,1)/a(0))
RES["builders_by_country"]=BC
RES["E6_robust"]={}
for t in (15,25,40):
    q=[c for c in allc if c in dsw and c in wage and dsw[c][0]>=t]; x=[price(c,"ChatGPT Plus")[1]/wage[c] for c in q]; y=[dsw[c][1]/dsw[c][0] for c in q]; pr=partial(x,y,[lg(c) for c in q]); RES["E6_robust"][str(t)]=dict(n=len(q),rho=sp(x,y),partial=pr,p_partial=pt(pr,len(q)))
v=sorted(((price(c,"ChatGPT Plus")[0],c) for c in allc),reverse=True); RES["dearest_plus_list_usd"]=[(c,x) for x,c in v[:4]]; RES["cheapest_plus_list_usd"]=[(c,x) for x,c in v[-3:]]
G=os.path.join(RAW,"survey_governance_keywords.csv")
if os.path.exists(G):
    kw=["regional_pricing_strict","regional_pricing","public_provision_strict","public_provision","ubi","tax_ai"]; g=rd("survey_governance_keywords.csv"); E7={}
    for k in kw:
        def share(f): n=sum(int(r["n_english_interviews"]) for r in g if f(r)); return dict(n=n,hits=sum(int(r[k]) for r in g if f(r)),pct=100*sum(int(r[k]) for r in g if f(r))/n)
        inc=lambda r: W(iso2.get(r["iso2"],""),"gdp_pc_usd"); lp_=lambda r: r["asks_lower_prices"]=="1"
        num_=den=v=0
        for c in sorted({r["iso2"] for r in g}-{"unknown"}):
            m={r["asks_lower_prices"]:(int(r["n_english_interviews"]),int(r[k])) for r in g if r["iso2"]==c}
            if "0" in m and "1" in m: (n0,b),(n1,a)=m["0"],m["1"]; w_=n1*n0/(n1+n0); num_+=w_*(a/n1-b/n0); den+=w_; v+=w_*w_*(a*(n1-a)/n1**3+b*(n0-b)/n0**3)
        poor_pc=lambda r: lp_(r) and inc(r) and inc(r)<13000
        E7[k]=dict(poor_price_complainers=share(poor_pc),rich_price_complainers=share(lambda r: lp_(r) and inc(r) and inc(r)>=13000),price_complainers=share(lp_),others=share(lambda r: not lp_(r)),gdp_below_13k=share(lambda r: inc(r) and inc(r)<13000),gdp_13k_plus=share(lambda r: inc(r) and inc(r)>=13000),mh_rd_pp=100*num_/den,mh_se_pp=100*math.sqrt(v)/den)
    RES["E7_governance_keywords"]=E7
# ---------- robustness: drop countries with fewer than 30 developer-pay responses (no random draws, so nothing above changes) ----------
npay={}
for r in rd("dev_all_countries.csv"):
    c=SO.get(r["country_so"]) or nm.get(r["country_so"])
    if c: npay[c]=int(r["n_pay_2024_2026"])
THIN=[c for c in P23 if D[c]["dev_wage_n_2024_2026"]<30]; ok30={c for c,n in npay.items() if n>=30}
def chinese(keep,t=25):
    q=[c for c in allc if c in dsw and c in wage and dsw[c][0]>=t and keep(c)]; x=[price(c,"ChatGPT Plus")[1]/wage[c] for c in q]; y=[dsw[c][1]/dsw[c][0] for c in q]; g=[lg(c) for c in q]; a,b=partial(x,y,g),partial(g,y,x)
    return dict(n=len(q),rho=sp(x,y),partial=a,p_partial=pt(a,len(q)),partial_gdp_given_pwr=b,min_pay_n=min(npay[c] for c in q))
RES["thin_pay"]=dict(countries={c:D[c]["dev_wage_n_2024_2026"] for c in THIN},
 builders_all=mh(0,1),builders_drop3=mh(0,1,set(cells)-set(THIN)),builders_pay30=mh(0,1,ok30),builders_thin3_only=mh(0,1,set(THIN)),
 chinese_all=chinese(lambda c:True),chinese_drop3=chinese(lambda c:c not in THIN),chinese_pay30=chinese(lambda c:c in ok30),
 chinese_pay30_by_threshold={str(t):chinese(lambda c:c in ok30,t) for t in (15,25,40)},
 thin3_in_chinese_sample=[c for c in THIN if c in dsw and c in wage and dsw[c][0]>=25],chinese_sample_pay_under_30=sorted(c for c in allc if c in dsw and c in wage and dsw[c][0]>=25 and c not in ok30),
 prespecified_rho={t["id"]:dict(n=t["n_wage30"],rho=t["rho_wage30"]) for t in T})
# ---------- Anthropic, nine months to 30 September 2026, US$ million, unaudited: S-1/A No. 2 (10 Nov 2026), Note 8 and statement of operations; same in the final prospectus (Form 424B4, 19 Nov 2026). Checked by check_note8.py ----------
A=dict(revenue=33242,cost_of_revenue=4812,rnd=19240,sales_marketing=6619,compute=18808,personnel=4863,partners=5529,other=5302,opex=34502,operating_loss=1260,subscription=6936,consumption=26306)
A25=dict(revenue=2545,cost_of_revenue=1796)                # same months of 2025
check("Anthropic prospectus lines add up",A["compute"]+A["personnel"]+A["partners"]+A["other"]==A["opex"] and A["opex"]-A["revenue"]==A["operating_loss"] and A["subscription"]+A["consumption"]==A["revenue"])
RES["anthropic_9m_2026"]=dict(usd_m=A,usd_bn={k:v/1000 for k,v in A.items()},gross_margin=1-A["cost_of_revenue"]/A["revenue"],gross_margin_9m_2025=1-A25["cost_of_revenue"]/A25["revenue"],
 margin_after_all_compute=1-A["compute"]/A["revenue"],operating_margin=-A["operating_loss"]/A["revenue"],subscription_share=A["subscription"]/A["revenue"],note="Gross margin is our arithmetic from the functional-expense note; the company reports no gross-margin line.")
with open(os.path.join(ROOT,"data","results.json"),"w",encoding="utf-8",newline="\n") as f: json.dump(RES,f,indent=1)     # same bytes on every OS
if __name__=="__main__":
    print("sanity:",all(RES["sanity"].values()),"| panel rows",len(panel))
    for t in T: print({k:(round(v,4) if isinstance(v,float) else v) for k,v in t.items()})
    if 1:
        import build_bib, figures, render
        for k in ("fool2026margin","insider2026s1"): build_bib.ALIAS.pop(k,None)     # second-hand readings of the prospectus, replaced by the filing itself
        build_bib.ALIAS.update(anthropic2026prospectus="canonB_s1_424b4",anthropic2026s1a="canonB_s1a2",openai2026impact="usage_oa_impact",openai2026wallet="usage_oa_wallet",techcrunch2026payers="usage_tc_100m",broadbandcommission2018target2="bbc_target2")
        render.run(ROOT,RES,D,P23); figures.draw(ROOT,D,P23,RES,story,W,price,allc,wage,dsw)
        print("figures written")
    if "--urls" in sys.argv:
        import urlcheck; urlcheck.run(ROOT)
