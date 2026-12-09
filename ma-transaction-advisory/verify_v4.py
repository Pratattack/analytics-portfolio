"""Additional checks for all v0.4 cases and source-coverage report."""
import json,pathlib,math,statistics,collections,openpyxl,csv
from verify_integrated import operating,OVER
ROOT=pathlib.Path(__file__).parent;D=json.loads((ROOT/'deals.json').read_text()); rows=json.loads((ROOT/'five_year_extracts.json').read_text())
checks=0
def verify(y,x,label):
 global checks
 assert (y==x if isinstance(x,str) else isinstance(y,(int,float)) and math.isclose(x,y,rel_tol=1e-9,abs_tol=.001)),(label,y,x)
 checks+=1
for case in range(4):
 for id,d in D.items():
  root=ROOT if case==0 else pathlib.Path('/tmp/ma_case'+str(case+1))
  w=openpyxl.load_workbook(root/id/f'{id}_screening.xlsx',data_only=True)
  f=lambda sh,r,c=2:w[sh].cell(r,c).value
  for j,role in enumerate(['buyer','target']):
   seg=d['segments'][role]; sh=('Target' if j else 'Buyer')+' segments'; total=5+len(seg)
   verify(f(sh,total),d[role+'_sales'],(id,case,role,'base'))
   for n in range(5):
    verify(f(sh,total,n+3),sum(z['sales']*(1+z['volume']+z['price']+OVER[case][0])**(n+1) for z in seg),(id,case,role,n))
  # PPA
  eq=f('Merger financing',7); book=f('PPA allocation',6); step=eq*.2
  verify(f('PPA allocation',15),eq-(book+step-step*d['tax']),(id,case,'goodwill'))
  verify(f('PPA allocation',16),0,(id,case,'PPA balance'))
  # Target market EV/EBITDA denominator
  if id!='atlas':
   peers=[z['multiple'] for z in d['valuation_peers'][:-1]]
   for rn,val in [(12,min(peers)),(13,max(peers)),(14,statistics.median(peers)),(17,d['market_target_ev']/d['valuation_peers'][-1]['multiple'])]:verify(f('Trading comparables',rn),val,(id,case,rn))
  # Independent financing tranches
  debt=f('Merger financing',11);fixed=debt*.6;floating=debt*.4;pay=floating*.1
  for n in range(5):
   intr=fixed*d['rate']+floating*(d['rate']+OVER[case][4]+.005);bullet=fixed if n==4 else 0
   avail=f('Merger financing',37,n+3)-f('Merger financing',38,n+3)-f('Merger financing',39,n+3)
   for rn,val in [(13,bullet),(14,pay),(15,intr),(18,max(0,bullet+pay+intr-avail))]:verify(f('New debt tranches',rn,n+3),val,(id,case,n,rn))
   fixed-=bullet;floating-=pay
  for col in range(2,5):
   get=lambda n:f('Regulatory remedies',n,col)
   delta=2*get(5)*get(6);post=get(7)+delta;flag='FLAG' if delta>100 and (post>1800 or get(5)+get(6)>30) else 'NO FLAG'
   dcf=f('Integrated valuation',13);sy=f('Value and thresholds',10);offer=f('Merger financing',5);inte=f('Merger financing',8);fees=f('Merger financing',9)
   lost=f('Target operating',6,3)*d['fx']*f('Forecast inputs',34,6)*get(8);proceeds=lost*get(9)
   surplus=dcf*(1-get(8))+proceeds+sy*(1-get(10))/(1+d['wacc'])**get(11)-offer-inte-fees-inte*get(12)
   for rn,val in [(13,delta),(14,post),(15,flag),(21,surplus)]:verify(get(rn),val,(id,case,col,rn))
   if col==2:verify(get(21),f('Value and thresholds',11),(id,case,'no remedy'))
  for i in range(5):
   debt=f('Merger financing',41,i+3);eb=f('Merger financing',26,i+3);ffo=eb-f('Merger financing',29,i+3)-f('Merger financing',31,i+3)
   verify(f('Credit assessment',5,i+2),debt/eb,(id,case,'gross leverage'))
   verify(f('Credit assessment',7,i+2),ffo/debt if debt else 0,(id,case,'FFO debt'))
print(checks,'additional Excel/Python checks passed')
# Source ID coverage and balance checks
index={(id,z[0]) for id,d in D.items() for z in d['sources']}
assert len({(a,b,y,m) for a,b,_,y,m,*_ in rows})==len(rows)
assert all((a,part.strip()) in index for a,b,c,y,m,v,cur,z in rows for part in z.split('|')[0].split(','))
coverage=[]
for id,d in D.items():
 for role in ['buyer','target']:
  r=[x for x in rows if x[0]==id and x[1]==role]; n=collections.Counter(x[3] for x in r)
  for year,count in sorted(n.items()):
   x={z[4]:z[5] for z in r if z[3]==year}
   bs='NOT EXTRACTED'
   if {'Total assets','Total liabilities','Total equity'}<=set(x):
    gap=x['Total assets']-x['Total liabilities']-x['Total equity'];bs=f'{gap:.3f}'
    assert abs(gap)<=(1.01 if id=='glacier' else .2),(id,role,year,gap)
   coverage.append([id,role,year,count,bs])
with (ROOT/'source_coverage.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['project','role','year','observations','historical_asset_liability_equity_gap_local_m']);w.writerows(coverage)
print(len(rows),'historical observations; all registered source IDs; balance checks only where all three totals extracted.')
