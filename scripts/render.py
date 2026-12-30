"""Fill scripts/paper_template.md with values from results and panel -> paper/BUI_WP001.md. Token: {{path|format}}; path starts at RES, or D.<ISO3>.<column>."""
import os, re
def run(ROOT,RES,D,P):
    src=os.path.join(ROOT,"scripts","paper_template.md")
    if not os.path.exists(src): return
    if "E7_governance_keywords" not in RES:
        raise ValueError("Cannot render WP001 without the E7 survey governance results")
    T={t["id"]:t for t in RES["prespecified"]}; root=dict(RES,D=D,T=T)
    # Subtract the unrounded monthly checkout amounts and hours, not the displayed values.
    root["upgrade"] = {
        code: dict(usd=D[code]["pro200_checkout_usd"] - D[code]["plus_checkout_usd"],
                   hours=D[code]["pro200_hours_of_dev_work"] - D[code]["plus_hours_of_dev_work"])
        for code in ("BRA", "USA")
    }
    import build_bib; ref=build_bib.run(ROOT); cf=RES["cannibalisation"]
    br=lambda c: cf[c]["go_net"]/(cf[c]["plus_net"]-cf[c]["go_net"])
    e=RES["E6_chinese_vendor"]; root.update(E6N=e["n_countries_high"],E6IND=e["india_answers"],E6TOT=e["n_high"])
    v=cf["IND"]; root["IND17"]=v["go_net"]-.119/.702*(v["plus_net"]-v["go_net"])
    root.update(INDBREAK=br("IND"),BRABREAK=br("BRA"),INDSHARE=100*0.024/RES["scale"]["india_mission_usd_bn"],INDSHARE_HALF=100*0.012/RES["scale"]["india_mission_usd_bn"])
    g=RES["E7_governance_keywords"]; root["REGPUB"]=g["regional_pricing_strict"]["poor_price_complainers"]["pct"]/g["public_provision_strict"]["poor_price_complainers"]["pct"]
    root["ENGN"]=g["ubi"]["price_complainers"]["n"]+g["ubi"]["others"]["n"]
    ch=RES["E5_change"]["change_pct"]; ch.update({c+"_abs":abs(ch[c]) for c in ("KEN","NGA","USA")})
    root["DESK_PWR"],root["DESK_COD"]=RES["pwr_vs_desktop"]["rho"],RES["coding_vs_desktop"]["rho"]
    n=lambda v,f: "NA" if v is None or v=="NA" else format(v,f)
    def pv(p): return "<0.001" if p<.001 else f"{p:.3f}"
    order=sorted(P,key=lambda c:D[c]["pwr_plus_dev_pct"])
    t1=["| Country | Developer pay, US$/month (n) | Plus at checkout, US$ | Go | Plus | Pro 100 | Pro 200 | Pro 500 | Plus, % of professionals' pay |","|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for c in order:
        d=D[c]; t1.append(f'| {d["country"]}{"†" if d["dev_wage_n_2024_2026"]<30 else ""} | {d["dev_wage_month_gross_nominal_usd"]:,.0f} ({d["dev_wage_n_2024_2026"]:,}) | {d["plus_checkout_usd"]:.2f} | {d["pwr_go_dev_pct"]:.2f}% | {d["pwr_plus_dev_pct"]:.2f}% | {d["pwr_pro100_dev_pct"]:.1f}% | {d["pwr_pro200_dev_pct"]:.1f}% | {d["pwr_pro500_dev_pct"]:.1f}% | {n(d["pwr_plus_professional_pct"],".1f")}{"%" if d["pwr_plus_professional_pct"] else ""} |')
    lab={"H1":"Claude usage per capita index","H2":"Wants better access, mainly because of cost","H3":"Wants safer AI","H4":"Coding share of usage"}
    t2=["| Hypothesis (expected sign) | n | ρ with price-to-wage | Holm p | Leave-one-out range | ρ with log GDP per capita | Partial ρ, price-to-wage given GDP (p) | Partial ρ, GDP given price-to-wage |","|---|---:|---:|---:|---:|---:|---:|---:|"]
    for h,t in T.items(): t2.append(f'| {h}: {lab[h]} ({"+" if t["expected_sign"]>0 else "−"}) | {t["n"]} | {t["rho"]:.2f} | {pv(t["p_holm"])} | {t["loo_min"]:.2f} to {t["loo_max"]:.2f} | {t["rho_gdp"]:.2f} | {t["partial_given_gdp"]:.2f} ({pv(t["p_partial"])}) | {t["partial_gdp_given_pwr"]:.2f} |')
    B=RES["bounds"]["by_country"]
    t3=["| Country | Estimated AI users, millions (ages 15–64) | No income restriction, 100M payers | Income-monotone, 100M payers | Income-monotone, 120M payers | Separate estimates of payment for AI |","|---|---:|---:|---:|---:|---|"]
    ob={"USA":"13% of adults (survey); 2.9% (cards)","GBR":"5% of adults (survey); 5.1% (bank data)","ARG":"10% of adults (survey)","DEU":"13% of AI users (survey)"}
    for c in sorted(P,key=lambda c:B[c]["upper_monotone"]):
        b=B[c]; f=lambda v: "100% (uninformative)" if v>=.9995 else f"{100*v:.1f}%"
        t3.append(f'| {D[c]["country"]} | {b["users_m"]:.1f} | {f(b["upper_no_assumption"])} | {f(b["upper_monotone"])} | {f(b["upper_monotone_120m"])} | {ob.get(c,"NA")} |')
    g=RES.get("E7_governance_keywords",{}); nm={"regional_pricing_strict":"Regional or country-based pricing (strict)","regional_pricing":"Same, broad pattern","public_provision_strict":"Public provision, right to AI, free for all (strict)","public_provision":"Same, broad pattern","ubi":"Basic income","tax_ai":"Taxing AI"}
    t4=["| Mentioned in English interviews | Asks for lower prices | Everyone else | Within-country difference, pp (SE) | GDP per capita under $13,000 | $13,000 and over |","|---|---:|---:|---:|---:|---:|"]
    for k,l in nm.items():
        if k in g: v=g[k]; t4.append(f'| {l} | {v["price_complainers"]["pct"]:.2f}% | {v["others"]["pct"]:.2f}% | {v["mh_rd_pp"]:+.2f} ({v["mh_se_pp"]:.2f}) | {v["gdp_below_13k"]["pct"]:.2f}% | {v["gdp_13k_plus"]["pct"]:.2f}% |')
    t5=["| Country | Go net of tax, US$ | Plus net of tax, US$ | Break-even ratio of downgrades to new buyers | Serving budget in the first scenario, US$/month | Uncached input that budget buys: GPT-6 Luna / Sonnet 5.6 / GPT-6.3 Astra (million tokens) |","|---|---:|---:|---:|---:|---:|"]
    for c,v in RES["cannibalisation"].items(): t5.append(f'| {D[c]["country"]} | {v["go_net"]:.2f} | {v["plus_net"]:.2f} | {v["go_net"]/(v["plus_net"]-v["go_net"]):.2f} | {v["max_serving_cost_usd"]:.2f} | {v["mtok_uncached_luna"]:.1f} / {v["mtok_uncached_sonnet"]:.2f} / {v["mtok_uncached_astra"]:.2f} |')
    tb=dict(TABLE1=t1,TABLE2=t2,TABLE3=t3,TABLE4=t4,TABLE5=t5)
    def sub(m):
        k=m[1]
        if k=="REFERENCES":
            keys=sorted(set(re.findall(r"@([A-Za-z][\w]+)",src_text))); miss=[q for q in keys if q not in ref]
            if miss: raise SystemExit(f"uncited keys missing from bib: {miss}")
            return "\n".join(f"- [{q}] {ref[q]}" for q in keys)
        if k in tb: return "\n".join(tb[k])
        path,_,f=k.partition("|"); v=root
        seg=path.split(".")
        while seg:
            for j in range(1,len(seg)+1):                                  # keys such as "Claude Sonnet 5.6" contain dots
                q=".".join(seg[:j])
                if isinstance(v,list): v=v[int(q)]; break
                if q in v: v=v[q]; break
            else: raise KeyError(path)
            seg=seg[j:]
        return pv(v) if f=="p" else format(v,f) if f else str(v)
    src_text=open(src,encoding="utf-8").read().split("---",2)[2]; head="---"+open(src,encoding="utf-8").read().split("---",2)[1]+"---"
    t=head+re.sub(r"\{\{(.+?)\}\}",sub,src_text)
    t=re.sub(r"(?<=[\s(|+])-(?=\d)","−",t)
    open(os.path.join(ROOT,"paper","BUI_WP001.md"),"w",encoding="utf-8",newline="\n").write(t)
    body=t.split("## References")[0]; prose=re.sub(r"(?m)^\|.*$|^!\[.*$","",body); print("paper words: prose",len(prose.split()),"| with tables",len(body.split()))
