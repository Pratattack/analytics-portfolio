"""Compare interactive JavaScript outputs against all four rebuilt Excel scenario versions."""
import json,openpyxl,pathlib,subprocess,math
from verify_integrated import verify
p=pathlib.Path(__file__).parent;lines=[];N=0;Q=0
js=json.loads(subprocess.check_output(['node','-e',"const{simulate}=require('./integrated_dashboard.js'),d=require('./deals.json'),s=require('./financial_spreads.json');console.log(JSON.stringify(Object.fromEntries(Object.keys(d).map(id=>[id,[0,1,2,3].map(i=>simulate(id,d[id],s[id],i))]))))"],text=True,cwd=p))
for case in range(1,5):
 root=p if case==1 else pathlib.Path('/tmp/ma_case'+str(case))
 n,rows=verify(root,case-1);N+=n;lines.append(f'Case {case}: {n} independently checked cells, no cached formula errors.')
 for id,*_ in rows:
  w=openpyxl.load_workbook(root/id/(id+'_screening.xlsx'),data_only=True);v=w['Value and thresholds'];m=w['Merger financing'];j=js[id][case-1]
  for rn,k in [(5,'dcf'),(6,'offer'),(11,'surplus'),(12,'maxEV'),(13,'minSynergy'),(16,'maxDebtShare')]:
   assert math.isclose(v.cell(rn,2).value,j[k],rel_tol=1e-9,abs_tol=.001),(id,case,k,v.cell(rn,2).value,j[k]);Q+=1
  for i,r in enumerate(j['rows']):
   for k,rn in [('leverage',44),('acc',36),('roic',47),('debt',43)]:
    a=m.cell(rn,i+3).value;b=r[k];assert a=='N/M' and b is None or isinstance(a,(float,int)) and math.isclose(a,b,rel_tol=1e-9,abs_tol=.001),(id,case,k,a,b);Q+=1
lines.append(f'Total: {N} Python/Excel comparisons plus {Q} JavaScript/Excel dashboard comparisons across 12 cases.')
for id in js:
 w=openpyxl.load_workbook(p/id/(id+'_screening.xlsx'));n=sum(c.data_type=='f' for sh in w for row in sh for c in row)
 lines.append(f'{id}: {len(w.sheetnames)} sheets, {n} formulas. Base selector saved.')
(p/'integrated_audit.txt').write_text('\n'.join(lines)+'\n');print('\n'.join(lines))
