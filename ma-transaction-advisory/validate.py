"""Reproduce the spreadsheet screening calculations without Excel. Run from any directory."""
import json, pathlib, csv, math, sqlite3
import openpyxl
ROOT=pathlib.Path(__file__).parent
DEALS=json.loads((ROOT/'deals.json').read_text())
SCENARIOS={'Base':(1,1,1,1,0,1),'Upside':(.9,1.05,1.2,.8,-.005,1),'Downside':(1.1,.9,.65,1.3,.015,.95),'Severe':(1.15,.75,.35,1.6,.03,1.10)}
def dcf(d):
    r=d['target_sales']*d['fx'];flows=[]
    for t in range(1,6):
        prev=r;r*=1+d['growth']
        ebit=r*(d['margin']-d['da'])
        flow=ebit*(1-d['tax'])+r*(d['da']-d['capex'])-(r-prev)*d['wc']
        flows.append(flow)
    assert d['wacc']>d['terminal_growth']
    return sum(x/(1+d['wacc'])**t for t,x in enumerate(flows,1))+flows[-1]*(1+d['terminal_growth'])/(d['wacc']-d['terminal_growth'])/(1+d['wacc'])**5
def screen(d,s):
    price,eb,sy,inte,rate,fx=s
    target=d['target_ebitda']*d['fx']*fx*eb;td=d['target_debt']*d['fx']*fx
    ev=d['target_ebitda']*d['fx']*fx*d['price_multiple']*price; eq=ev-td; integ=d['integration']*inte
    uses=eq+integ;new=uses*d['debt_pct'];equity=uses-new
    synergy=d['synergy']*sy;combined=d['buyer_ebitda']+target+synergy
    debt=d['buyer_debt']+td+new;limit=d['leverage_limit'];maxdebt=max(0,limit*combined-d['buyer_debt']-td)
    w=d['wacc'];factor=(1-d['tax'])*(1/3/(1+w)+2/3/(1+w)**2+1/w/(1+w)**2);pv=synergy*factor;v=dcf(d)*fx*eb
    return [target,td,ev,eq,integ,uses,new,equity,new+equity,new+equity-uses,synergy,combined,debt,debt/combined,new*(d['rate']+rate),maxdebt,min(1,maxdebt/uses),max(0,debt/limit-d['buyer_ebitda']-target),limit-debt/combined,pv,v,v+pv-ev-integ,v+pv-integ,max(0,(ev+integ-v)/factor)]
def main():
    log=[];out=[];hist=[]
    for id,d in DEALS.items():
        p=ROOT/id/(id+'_screening.xlsx')
        wf=openpyxl.load_workbook(p,data_only=False);wc=openpyxl.load_workbook(p,data_only=True)
        checks=0
        assert math.isclose(wc['DCF']['B16'].value,dcf(d),rel_tol=1e-10)
        for c,(name,s) in enumerate(SCENARIOS.items(),2):
            vals=screen(d,s if id!='atlas' else (*s[:5],1))
            for r,v in enumerate(vals,12):
                x=wc['Scenario'].cell(r,c).value
                assert isinstance(x,(int,float)) and math.isclose(x,v,rel_tol=1e-9,abs_tol=1e-8),(id,name,r,x,v)
                checks+=1
            out.append([id,name,vals[2],vals[13],vals[16],vals[17],vals[21],vals[22],vals[23]])
        if id=='atlas':
            a=wc['Atlas PPA']; assert a['B12'].value==4040 and a['B17'].value==2633 and a['B19'].value==4816 and a['B21'].value==0
            for r,wacc in enumerate([.085,.0925,.1],40):
                for c,multiple in enumerate([4,5,6],2):
                    ev=sum(x/(1+wacc)**(i+.5) for i,x in enumerate([141,39,44,116,199]))+1190*multiple/(1+wacc)**5
                    assert math.isclose(wc['Atlas evidence'].cell(r,c).value,ev,rel_tol=1e-9)
            log.append('Atlas: reported PPA reconciles exactly to $4,816m; 9 forecast-based exit multiple sensitivity cells matched Python.')
        errors=[(s.title,c.coordinate,c.value) for s in wc for row in s for c in row if c.data_type=='e']
        assert not errors,errors
        formula_count=sum(c.data_type=='f' for s in wf for row in s for c in row)
        assert formula_count>=140
        log.append(f'{id}: {checks} merger outputs matched independent Python, standalone DCF matched, {formula_count} formulas present, no cached Excel errors.')
        for row in d['history']:hist.append([id,*row])
    for file,head,rows in [('screening_results.csv',['project','scenario','offer_ev','leverage','max_debt_share','min_synergy','surplus_proxy','max_ev','min_economic_synergy'],out),('historical_extracts.csv',['project','company','metric','year','value','currency','source_id'],hist)]:
        with (ROOT/file).open('w',newline='') as f: w=csv.writer(f);w.writerow(head);w.writerows(rows)
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE historical(project,company,metric,year INTEGER,value REAL,currency,source_id)')
    db.executemany('INSERT INTO historical VALUES(?,?,?,?,?,?,?)',hist)
    duplicate=db.execute('SELECT project,company,metric,year,COUNT(*) FROM historical GROUP BY 1,2,3,4 HAVING COUNT(*)>1').fetchall()
    assert not duplicate
    log.append(f'SQL uniqueness: {len(hist)} historical extracts, no duplicate keys.')
    (ROOT/'audit.txt').write_text('\n'.join(log)+'\nLIMITATIONS: Cached formula and Python reconciliation only. No independent filing line-by-line verification, full balance-sheet reconciliation, actual market valuation or desktop/mobile browser test yet.\n')
    print('\n'.join(log))
if __name__=='__main__':main()
