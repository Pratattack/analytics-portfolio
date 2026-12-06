from pathlib import Path
import csv, sqlite3, json
P=Path(__file__).parent
S=['2009/10','2010/11','2011/12','2012/13','2013/14','2014/15','2015/16','2016/17','2017/18']
base=[4.5,12.75,16,16,16,16,16,11,11]; tagged=[22.5,28.5,70.75,105.75,111.5,107.2,120.17,129.59,134.73]
mancini=[.791495,1.982411,5.029926,1.062537,0,0,0,0,0]; toure=[0,1.7,1.7,1,1,1,1,0,0]; cook=[0,0,.5,0,0,0,0,0,0]; ford_income=[0,0,0,24.5,0,-1.5,0,0,-5.625]; ford_exp=[0,0,0,0,9.961,13.557,13.118,12.778,0]
header=['season','sponsor_base','owner_tagged','reported_sponsor','mancini','toure','cook','fordham_income_overstatement_net','fordham_expense_omission','profit_overstatement','rolling_3yr_adjustment']
rows=[]
for i,s in enumerate(S):
 t=tagged[i]+mancini[i]+toure[i]+cook[i]+ford_income[i]+ford_exp[i]; rows.append([s,base[i],tagged[i],base[i]+tagged[i],mancini[i],toure[i],cook[i],ford_income[i],ford_exp[i],t,None])
 if i>=2: rows[i][-1]=sum(r[-2] for r in rows[i-2:i+1])
psr=[['2015/16',105,310.8,205.8,109.4],['2016/17',105,291.3,186.3,74.5],['2017/18',105,387.1,282.1,141.3]]
uefa=[[s,a,b] for s,a,b in zip(S[4:],[237.9,133.1,125.2,402.3,403.8],[205.4,91.9,85.7,279.4,263.5])]
peers=[['Real Madrid',750.9],['Manchester United',665.8],['Bayern Munich',629.2],['Manchester City',568.4],['Liverpool',513.7],['Chelsea',505.7],['Arsenal',439.2]]
# Cash proxy, not actual cash flow: 2025 disclosed revenue, non-player-trading operating expense; hypothetical cash conversion.
scenarios={'Base':[1,1,1,1,0,0], 'No Europe':[.9,0,.98,.9,25,20], 'Relegation stress':[.55,0,.35,.65,75,60], 'Expulsion stress':[.3,0,.1,.5,100,80]}
def stress(v):
 m,u,d,c,f,sale=v; out=[]; cumulative=0
 for y in range(1,5):
  revenue=75.084*m+70.651*u+207.976*d+340.383*c; cost=620.685*(1-(1-m)*.45)**y; net=revenue-cost-(f if y==1 else 0)+(sale if y==1 else 0); cumulative+=net; out.append([y,revenue,cost,net,cumulative,max(0,-cumulative)])
 return out
def write(name,h,r):
 with (P/'data'/name).open('w',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r)
def main():
 write('reconstruction.csv',header,rows);write('psr.csv',['season','limit_gbp_m','restated_loss','breach','fmv_breach'],psr);write('uefa.csv',['season','breach_eur_m','fmv_breach_eur_m'],uefa);write('peers.csv',['club','revenue_eur_m_2017_18'],peers);write('stress.csv',['scenario','year','revenue','cost_proxy','net_proxy','cumulative','funding_gap_proxy'],[[k,*r] for k,v in scenarios.items() for r in stress(v)])
 assert abs(sum(tagged)-830.69)<1e-7 and abs(sum(base)-119.25)<1e-7 and abs(sum(ford_exp)-49.414)<1e-7 and abs(sum(mancini)-8.866369)<1e-7 and abs(sum(toure)-7.4)<1e-7
 assert all(abs(r[2]-r[1]-r[3])<1e-7 and r[4]>0 for r in psr); assert all(r[1]>r[2]>0 for r in uefa)
 db=sqlite3.connect(P/'outputs/evidence.sqlite');
 for file in (P/'data').glob('*.csv'):
  with file.open() as f: reader=csv.reader(f);h=next(reader);db.execute(f'DROP TABLE IF EXISTS {file.stem}');db.execute(f'CREATE TABLE {file.stem} ('+','.join('"'+x+'"' for x in h)+')');db.executemany(f'INSERT INTO {file.stem} VALUES ('+','.join('?' for x in h)+')',reader)
 db.commit();db.close();print('PASS: source totals, rolling periods, PSR and UEFA arithmetic')
if __name__=='__main__': main()
