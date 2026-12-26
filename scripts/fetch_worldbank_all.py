"""World Bank covariates for all economies (latest non-empty value since 2019), fetched in parallel."""
import csv, json, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"data","raw")
I={"NY.GDP.PCAP.CD":"gdp_pc_usd","NY.GDP.PCAP.PP.CD":"gdp_pc_ppp","PA.NUS.GDP.PLI":"price_level_us100","IT.NET.USER.ZS":"internet_pct",
   "SP.POP.1564.TO":"pop_15_64","SP.POP.TOTL":"pop_total","EG.ELC.ACCS.ZS":"electricity_pct","SE.TER.ENRR":"tertiary_enrol_pct","SL.UEM.ADVN.ZS":"unemp_advanced_edu_pct"}
def get(i):
    u=f"https://api.worldbank.org/v2/country/all/indicator/{i}?format=json&mrnev=1&per_page=400"
    for t in range(2):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=50))
            return i,[(x["countryiso3code"],x["date"],x["value"]) for x in d[1] if x["countryiso3code"] and x["value"] is not None and int(x["date"])>=2019]
        except Exception as e: err=str(e)
    return i,err
with ThreadPoolExecutor(5) as ex: res=list(ex.map(get,I))
with open(os.path.join(R,"wb_all.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["iso3","variable","indicator","year","value"])
    for i,rows in res:
        if isinstance(rows,str): print("FAILED",i,rows); continue
        print(i,len(rows))
        for r in rows: w.writerow([r[0],I[i],i,r[1],r[2]])
