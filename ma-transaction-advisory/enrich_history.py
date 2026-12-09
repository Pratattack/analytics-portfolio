"""Add primary-source operating cash flows and balance sheet totals, with source vintage."""
import json,csv,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'deals.json').read_text());s=json.loads((p/'financial_spreads.json').read_text())
# Values are local currency millions; published consolidated figures, no imputation.
sources={
'atlas':[
['A13','Herc FY2023 10-K','2024-02','FY2021–23','https://www.sec.gov/Archives/edgar/data/1364479/000136447924000006/hri-20231231.htm'],
['A14','Herc FY2021 10-K','2022-02','FY2020–21','https://www.sec.gov/Archives/edgar/data/1364479/000136447922000007/hri-20211231.htm'],
['A15','H&E FY2023 10-K','2024-02','FY2021–23','https://www.sec.gov/Archives/edgar/data/1339605/000095017024018750/hees-20231231.htm'],
['A16','H&E FY2021 10-K','2022-02','FY2020–21','https://www.sec.gov/Archives/edgar/data/1339605/000095017022001961/hees-20211231.htm'],
['A17','H&E FY2024 filing timestamp','2025-02-21','FY2024','https://www.sec.gov/Archives/edgar/data/1339605/000095017025024867/0000950170-25-024867-index-headers.html']],
'circuit':[
['C10','WESCO FY2023 annual report','2024-04','FY2021–23','https://www.sec.gov/Archives/edgar/data/929008/000119312524094737/d928776dars.pdf'],
['C11','WESCO FY2021 10-K balance sheet','2022-02','FY2020–21','https://www.sec.gov/Archives/edgar/data/929008/000092900822000009/R3.htm'],
['C12','Rexel FY2023 URD','2024-03','FY2021–23','https://www.rexel.com/app/uploads/2025/05/2023-universal-registration-document.pdf'],
['C13','Rexel FY2021 URD','2022-03-10','FY2020–21','https://www.rexel.com/content/uploads/sites/2/2022/03/rexel-urd-2021-english.pdf']],
'glacier':[
['G16','Nestlé FY2023 consolidated financial statements','2024-02','FY2022–23','https://www.nestle.com/sites/default/files/2024-02/2023-financial-statements-en.pdf'],
['G17','Nestlé FY2021 consolidated financial statements','2022-02','FY2020–21','https://www.nestle.com/sites/default/files/2022-02/2021-financial-statements-en.pdf'],
['G18','Danone FY2023 URD','2024-03','FY2022–23','https://www.danone.com/content/dam/corp/global/danonecom/investors/en-all-publications/2023/registrationdocuments/URDdanone2023interactive.pdf'],
['G19','Danone FY2021 URD','2022-03','FY2020–21','https://www.danone.com/content/dam/corp/global/danonecom/investors/en-all-publications/2021/registrationdocuments/URD2021accessibleeng.pdf']]}
historical={}
def add(id,role,year,source,**vals):
 for k,v in vals.items():
  historical.setdefault(id,[]).append([role,year,k.replace('_',' '),v,source])
# 2021 Herc CFO 743 in FY2023 recast presentation, vs 744.0 in FY2021; use 2023 reporting basis.
add('atlas','buyer',2020,'A14',Operating_cash_flow=610.9,Gross_cash_capex=385.5,Disposal_proceeds=199.1,Total_assets=3588.4,Total_liabilities=2846.4,Total_equity=742)
add('atlas','buyer',2021,'A14',Total_assets=4490.4,Total_liabilities=3513.5,Total_equity=976.9)
add('atlas','buyer',2021,'A13',Reported_net_income=224,Operating_cash_flow=743,Gross_cash_capex=641,Disposal_proceeds=112,Investing_cash_flow=-960)
add('atlas','buyer',2022,'A13',Reported_net_income=330,Operating_cash_flow=917,Gross_cash_capex=1272,Disposal_proceeds=128,Investing_cash_flow=-1682,Total_assets=5957,Total_liabilities=4849,Total_equity=1108,Cash=54,Receivables=523,Trade_payables=318)
add('atlas','target',2020,'A16',Operating_cash_flow=286.016,Cash=310.882,Total_assets=1980.484,Total_liabilities=1742.251,Total_equity=238.233)
add('atlas','target',2021,'A16',Cash=357.296,Total_assets=2080.447,Total_liabilities=1777.065,Total_equity=303.382)
add('atlas','target',2021,'A15',Reported_net_income=102.540,Operating_cash_flow=259.572,Gross_cash_capex=452.704,Disposal_proceeds=145.784,Investing_cash_flow=-170.975,Financing_cash_flow=-42.183)
add('atlas','target',2022,'A15',Reported_net_income=132.170,Operating_cash_flow=313.238,Gross_cash_capex=515.886,Disposal_proceeds=107.315,Investing_cash_flow=-546.537,Financing_cash_flow=-42.667,Cash=81.330,Total_assets=2291.699,Total_liabilities=1890.657,Total_equity=401.042)
add('circuit','buyer',2021,'C10',Operating_cash_flow=67.1,Investing_cash_flow=2.5)
add('circuit','buyer',2021,'C11',Total_assets=12617.699,Total_equity=3776.211)
add('circuit','buyer',2022,'C10',Reported_net_income=862.1,Operating_cash_flow=11.0,Investing_cash_flow=-283.6,Total_assets=14811.7,Total_liabilities=10362.1,Total_equity=4449.6,Cash=527.3,Inventory=3498.8)
add('circuit','buyer',2023,'C10',Reported_net_income=766.1,Operating_cash_flow=493.2,Investing_cash_flow=-89.6,Total_assets=15060.9,Total_liabilities=10029,Total_equity=5031.9,Cash=524.1,Inventory=3572.1)
add('circuit','target',2021,'C12',Total_assets=11553.7,Total_equity=4560.8)
add('circuit','target',2021,'C13',Operating_cash_flow=717.7,Gross_cash_capex=109.3,Disposal_proceeds=6.1)
add('circuit','target',2022,'C12',Total_assets=12909.7,Total_equity=5281.8,Operating_cash_flow=840.1,Gross_cash_capex=131.4,Disposal_proceeds=5.9,Investing_cash_flow=-182.1,Financing_cash_flow=-286.6)
add('circuit','target',2023,'C12',Total_assets=13649.6,Total_equity=5531.1,Operating_cash_flow=942.1,Gross_cash_capex=158.2,Disposal_proceeds=4.8,Investing_cash_flow=-709.3,Financing_cash_flow=-200.8)
add('glacier','buyer',2021,'G17',Total_assets=139142,Total_equity=53727,Operating_cash_flow=13864,Gross_cash_capex=5341)
add('glacier','buyer',2022,'G16',Total_assets=135182,Total_equity=42792,Reported_net_income=9596,Operating_cash_flow=11907,Gross_cash_capex=5361,Cash=5511,Inventory=15019)
add('glacier','buyer',2023,'G16',Total_assets=126550,Total_equity=36387,Reported_net_income=11509,Operating_cash_flow=15941,Gross_cash_capex=6203,Cash=4816,Inventory=11896)
add('glacier','target',2021,'G19',Total_assets=45420,Total_equity=17375,Total_liabilities=28045,Reported_net_income=1992,Operating_cash_flow=3474,Gross_cash_capex=1043,Cash=659,Inventory=1982,Receivables=2862)
add('glacier','target',2022,'G18',Total_assets=45281,Total_liabilities=27290,Operating_cash_flow=2964,Gross_cash_capex=873,Disposal_proceeds=30,Investing_cash_flow=-749)
add('glacier','target',2023,'G18',Total_assets=44486,Total_liabilities=28264,Operating_cash_flow=3442,Gross_cash_capex=847,Disposal_proceeds=15,Investing_cash_flow=-834)
# Additional audited older-statement lines (filed figures, same local million basis).
for yr,vals in [(2021,[35.1,388.1,2973.7,413.7,388.7,280.6,2042.5,86.3,66.3,224.1,30.4]),(2020,[33,301.2,2550.8,255.9,295.9,125.8,1781.8,92.6,20.4,73.7,29.4])]:
 add('atlas','buyer',yr,'A14',**dict(zip(['Cash','Receivables','PP&E incl rental fleet','ROU assets','Intangibles','Trade payables','Gross carrying debt','Net interest expense','Tax expense','Reported net income','Diluted average shares'],vals)))
for yr,vals in [(2021,[157.226,75.299,1228.737,151.222,24.991,95.604,1260.891,132.320,53.758,21.160]),(2020,[150.502,41.890,1098.342,152.662,28.961,75.262,1248.580,43.412,61.790,-13.428])]:
 add('atlas','target',yr,'A16',**dict(zip(['Receivables','Inventory','PP&E incl rental fleet','ROU assets','Intangibles','Trade payables','Gross carrying debt','Reported operating income','Net interest expense','Tax expense'],vals)))
add('circuit','buyer',2021,'C11',Cash=212.583,Receivables=2957.613,Inventory=2666.219,**{'PP&E incl rental fleet':379.012,'ROU assets':530.863,'Intangibles':1944.141,'Trade payables':2140.251,'Total liabilities':8841.488,'Gross carrying debt':4711.070})
add('glacier','buyer',2021,'G17',Cash=6988,Receivables=11155,Inventory=11982,**{'PP&E incl rental fleet':28345,'Intangibles':22223,'Trade payables':20907,'Total liabilities':85415,'Gross carrying debt':46574,'Reported operating income':11679,'D&A':3440})
# Additional IFRS consolidated totals and line items.
for yr,vals in [(2022,[92390,11116,30141,20237,20523,54312,12326,3541]),(2023,[90163,10995,30467,18225,19204,55241,14063,3458])]:
 add('glacier','buyer',yr,'G16',**dict(zip(['Total liabilities','Receivables','PP&E incl rental fleet','Intangibles','Trade payables','Gross carrying debt','Reported operating income','D&A'],vals)))
for yr,val in [(2024,102571),(2025,94093)]:add('glacier','buyer',yr,'G13',Total_liabilities=val)
for yr,vals in [(2022,[17992,1051,2619,3272,4899,14866]),(2023,[16222,2363,2341,2919,4779,16272])]:
 add('glacier','target',yr,'G18',**dict(zip(['Total equity','Cash','Inventory','Receivables','Trade payables','Gross carrying debt'],vals)))
for yr,vals in [(2022,[7627.8,895.4,2275.4,2617,2371.8,2308.6]),(2023,[8118.5,912.7,2386.4,2623.8,2299.3,2821.6])]:
 add('circuit','target',yr,'C12',**dict(zip(['Total liabilities','Cash','Inventory','Receivables','Trade payables','Gross carrying debt'],vals)))
add('circuit','target',2021,'C15',Total_liabilities=6992.9,Cash=573.5,Receivables=2353.2,Inventory=2057.2,**{'PP&E incl rental fleet':271.9,'Intangibles':1159,'ROU assets':1047.1,'Trade payables':2170,'Gross carrying debt':2122.9,'Reported operating income':911.8,'D&A incl impairment':315.6})
# Danone consolidated liabilities computed by adding reported current and noncurrent totals (G7 pp. 66–67).
add('glacier','target',2024,'G7',Total_liabilities=13707+13732)
add('glacier','target',2025,'G7',Total_liabilities=13476+14625)
# combine five-year history from additional extracts, base statements and previously sourced revenue.
rows=[]
for id,y in d.items():
 ids={z[0] for z in y['sources']};y['sources'] += [z for z in sources[id] if z[0] not in ids]
 for role,company in [('buyer',y['buyer']),('target',y['target'])]:
  cmap={};q=s[id][role];currency='CHF' if id=='glacier' and role=='buyer' else 'EUR' if id!='atlas' and role=='target' else 'USD'
  for r,yr,metric,val,source in historical[id]:
   if r==role:cmap[yr,metric]=(val,source)
  for yridx,yr in enumerate(q['years']):
   for metric,items in q['rows'].items():
    if items[yridx] is not None:cmap[yr,metric]=(items[yridx],q['source'])
  for name,metric,yr,val,cur,source in y['history']:
   if name==company and metric=='Sales' and (yr,'Revenue') not in cmap:cmap[yr,'Revenue']=(val,source)
  for (yr,metric),(val,source) in sorted(cmap.items()):
   rows.append([id,role,company,yr,metric,val,currency,source])
# Correct information vintage. FY2024 financials were filed after agreement.
if 'filed Feb 21, 2025' not in d['atlas']['notes']: d['atlas']['notes']+=' | FY2024 H&E 10-K filed Feb 21, 2025, two days after signing. Treat FY2024 full-year accounting as reconstructed information, not necessarily publicly available at the bid date.'
d['atlas']['date']='19 Feb 2025 signing reconstruction; FY2024 10-K published 21 Feb 2025; post-close observations through Q3 2026'
(p/'deals.json').write_text(json.dumps(d,indent=2))
with (p/'five_year_extracts.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['project','role','company','year','metric','value_millions','currency','source']);w.writerows(rows)
(p/'five_year_extracts.json').write_text(json.dumps(rows,indent=2))
print(len(rows),'source-dated observations')
for id in d:
 for role in ['buyer','target']:
  print(id,role,[(r[3],r[5]) for r in rows if r[0]==id and r[1]==role and r[4]=='Operating cash flow'])
