"""ChatGPT web list prices for every country in the Anthropic survey/usage data, from OpenAI's public
unauthenticated checkout price config (the file chatgpt.com/pricing reads), plus same-day FX for all currencies."""
import csv, json, os, time, urllib.request
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw")
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))
cc={r["iso2"]:r["iso3"] for r in csv.DictReader(open(os.path.join(R,"survey_story_all_countries.csv"),encoding="utf-8"))}
fx=get("https://open.er-api.com/v6/latest/USD"); rates=fx["rates"]
with open(os.path.join(R,"fx_all.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["currency","lcu_per_usd","as_of_utc","source_id"])
    for k,v in sorted(rates.items()): w.writerow([k,v,fx["time_last_update_utc"],"macro_erapi"])
plans={"go":"ChatGPT Go","plus":"ChatGPT Plus","prolite":"ChatGPT Pro 100","pro":"ChatGPT Pro 200","promax":"ChatGPT Pro 500"}
n=0; bad=[]
with open(os.path.join(R,"openai_checkout_all.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["iso2","iso3","plan","amount","currency","tax_flag","tax_type","tax_percent","source_url"])
    for c in sorted(cc):
        u="https://chatgpt.com/backend-anon/checkout_pricing_config/configs/"+c
        try: d=get(u)
        except Exception as e: bad.append((c,str(e)[:80])); time.sleep(2); continue
        cur=d.get("currency_config",d); 
        if n==0: print(json.dumps(d)[:1500])
        for k,p in plans.items():
            m=(cur.get(k) or {}).get("month") if isinstance(cur.get(k),dict) else None
            if m: w.writerow([c,cc[c],p,m.get("amount"),cur.get("symbol_code"),m.get("tax"),cur.get("tax_type"),cur.get("tax_percent"),u])
        n+=1; time.sleep(0.6)
print("ok",n,"failed",bad)
