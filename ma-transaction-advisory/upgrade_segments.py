import json,pathlib
p=pathlib.Path(__file__).parent; d=json.loads((p/'deals.json').read_text())
segments={
'atlas':[
[('Equipment rental',3189,.03,.02,'A11: 2024 rental growth driven by volume and rates; assume slower normalized demand'),('Used equipment',311,.00,.01,'A11: cyclical fleet disposal, limited growth'),('New equipment and parts',37,.01,.01,'A11: non-core sales'),('Service',31,.02,.02,'A11: recurring service demand')],
[('Equipment rental',1253.325,.035,.02,'A3: fleet utilization and pricing normalize after 2024'),('Used equipment',139.201,.015,.015,'A3: remarketing depends on fleet rotation'),('New equipment',55.597,.01,.01,'A3: lower structural priority'),('Parts, service and other',68.460,.025,.02,'A3: installed fleet supports service')]],
'circuit':[
[('Electrical & electronic solutions',8955.5,.025,.015,'C2: electrical demand, lower growth than FY25 organic 7.5%'),('Communications & security solutions',9101,.05,.015,'C2: data centers drive mix; normalize FY25 organic 16.7%'),('Utility and broadband solutions',5454.4,.005,.01,'C2: utility demand softness, modest recovery')],
[('Europe',9403.2,.015,.015,'C14: mature European markets and energy transition'),('North America',8906.8,.035,.015,'C14: infrastructure investment and data centers'),('Asia-Pacific',1104.6,.02,.015,'C14: reported 1104.7; minus 0.1 rounding to group sales')]],
'glacier':[
[('Powdered and liquid beverages',25144,.012,.025,'G3: 2025 RIG 0.7%, pricing 6.6%; normalize inflation'),('Water',3128,.01,.015,'G3: 2025 RIG 1%, pricing 2.9%'),('Milk products and ice cream',9698,.005,.015,'G3: mature category'),('Nutrition and health science',14304,.017,.012,'G3: specialty nutrition growth'),('Prepared dishes and cooking aids',10114,.002,.012,'G3: weaker demand'),('Confectionery',8696,.005,.025,'G3: pricing moderates from 8.8%'),('PetCare',18406,.022,.012,'G3: 2025 RIG 2.6%; modest price recovery')],
[('Essential dairy and plant-based',13158,.016,.016,'G6: 2025 LFL 3.5%, volume/mix 1.7%'),('Specialized nutrition',9277,.04,.017,'G6: 2025 LFL 7.4%, volume/mix 5.5%'),('Waters',4848,.012,.012,'G6: 2025 LFL 1.9%, volume/mix 0.3%')]]}
for id,x in d.items():
 x['segments']={r:[dict(zip(['name','sales','volume','price','evidence'],s)) for s in v] for r,v in zip(['buyer','target'],segments[id])}
 for r in ['buyer','target']:
  assert abs(sum(z['sales'] for z in x['segments'][r])-x[r+'_sales'])<.001,(id,r)
 if id=='circuit':
  for s in x['sources']:
   if s[0]=='C5':s[-1]='https://www.rexel.com/app/uploads/2026/03/Rexel-URD-2025-EN.pdf'
  x['sources']+=[['C14','Rexel FY2025 release segment sales','2026-02','FY2025','https://www.rexel.com/app/uploads/2026/01/PR-Q4-sales-FY-2025-results.pdf#page=17']]
(p/'deals.json').write_text(json.dumps(d,indent=2))
