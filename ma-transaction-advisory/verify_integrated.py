import json, pathlib, math, sys, csv
import openpyxl
from validate import DEALS, SCENARIOS
ROOT=pathlib.Path(__file__).parent
SP=json.loads((ROOT/'financial_spreads.json').read_text())
OVER=[(0,1,1,1,0),(0.015,1.05,.95,.95,-.005),(-.02,.9,1.1,1.1,.015),(-.05,.75,1.2,1.2,.03)]
def operating(id,d,j,case):
    r=SP[id]['target' if j else 'buyer']['rows']
    get=lambda x,default=0:r.get(x,[None,default])[1] if r.get(x,[None,default])[1] is not None else default
    rev=get('Revenue'); cash0=get('Cash'); cash=cash0; debt=get('Gross carrying debt'); eq=get('Total equity')
    ar0=get('Receivables'); inv0=get('Inventory'); ap0=get('Trade payables')
    pool=get('PP&E incl rental fleet')+get('Intangibles')+get('ROU assets')
    other_assets=get('Total assets')-cash-ar0-inv0-pool
    other_liab=get('Total liabilities',get('Total assets')-eq)-ap0-debt
    wc=ar0+inv0-ap0; rev0=rev
    grow=d['growth'] if j else {'atlas':.04,'circuit':.035,'glacier':.025}[id]
    margin=d['margin'] if j else d['buyer_ebitda']/d['buyer_sales']
    da=d['da'] if j else get('D&A')/rev
    cap=d['capex'] if j else (get('Gross cash capex')-get('Disposal proceeds'))/rev
    rate=({'atlas':.05,'circuit':.04,'glacier':.035} if j else {'atlas':.063,'circuit':.065,'glacier':.03})[id]
    div=.35 if j else (.78 if id=='glacier' else .25)
    g,m,c,w,i=OVER[case]; years=[]
    seg=d['segments']['target' if j else 'buyer']; seg_sales=[z['sales'] for z in seg]
    for t in range(5):
        seg_sales=[v*(1+z['volume']+z['price']+g) for v,z in zip(seg_sales,seg)]; rev=sum(seg_sales); eb=rev*margin*m; depreciation=rev*da; ebit=eb-depreciation
        interest=debt*(rate+i); pretax=ebit-interest; tax=max(0,pretax)*d['tax']; ni=pretax-tax
        ar=rev*ar0/rev0*w; inv=rev*inv0/rev0*w; ap=rev*ap0/rev0
        nwc=ar+inv-ap; delta=nwc-wc; wc=nwc
        capex=rev*cap*c; cfo=ni+depreciation-delta; before=cash+cfo-capex; dividend=max(0,ni)*div
        sweep=min(debt,before-dividend-cash0); debt-=sweep; cash=before-dividend-sweep
        pool+=capex-depreciation; assets=cash+pool+other_assets+ar+inv; liabilities=ap+debt+other_liab; eq+=ni-dividend
        ufcf=ebit-max(0,ebit)*d['tax']+depreciation-capex-delta
        years.append([rev,eb,depreciation,ebit,interest,pretax,tax,ni,ar,inv,ap,wc,delta,capex,cfo,before,dividend,sweep,debt,cash,pool,other_assets,assets,other_liab,liabilities,eq,assets-liabilities-eq,0,ufcf])
    return years
def verify(root,case):
    total=0; out=[]
    for id,d in DEALS.items():
        w=openpyxl.load_workbook(root/id/(id+'_screening.xlsx'),data_only=True)
        assert w['Forecast inputs']['B14'].value==case+1
        p,q=operating(id,d,0,case),operating(id,d,1,case)
        def chk(sheet,r,c,x):
            nonlocal total
            y=w[sheet].cell(r,c).value
            if isinstance(x,str):assert y==x,(id,sheet,r,c,y,x)
            else:assert isinstance(y,(float,int)) and math.isclose(y,x,rel_tol=1e-9,abs_tol=.001),(id,sheet,r,c,y,x)
            total+=1
        for sheet,values in [('Buyer operating',p),('Target operating',q)]:
            for t,vec in enumerate(values):
                for i,x in enumerate(vec):chk(sheet,i+5,t+3,x)
        price,_,sy,inte,rate,fx=list(SCENARIOS.values())[case]
        fx=d['fx']*(fx if id!='atlas' else 1); offer=d['target_ebitda']*fx*d['price_multiple']*price
        flow=[x[-1]*fx for x in q];dvalue=sum(x/(1+d['wacc'])**(t+1) for t,x in enumerate(flow))+flow[-1]*(1+d['terminal_growth'])/(d['wacc']-d['terminal_growth'])/(1+d['wacc'])**5
        chk('Integrated valuation',13,2,dvalue)
        # LBO
        entrydebt=d['target_ebitda']*fx*4;debt=entrydebt;cash=0
        for t,x in enumerate(flow):
            free=x-debt*(d['rate']+OVER[case][4])*(1-d['tax'])
            repay=min(debt,free);debt-=repay;cash+=max(0,free-repay)
            chk('Sponsor LBO',6,t+3,debt);chk('Sponsor LBO',14,t+3,cash)
        exit_ev=q[-1][1]*fx*d['price_multiple'];exit_eq=exit_ev-debt+cash
        chk('Sponsor LBO',21,7,(exit_eq/1.2**5+entrydebt)/1.01)
        # Merger
        td=d['target_debt']*fx;uses=offer-td+d['integration']*inte+offer*.01;new=uses*d['debt_pct'];equity=uses-new
        b=SP[id]['buyer']['rows'];t=SP[id]['target']['rows']
        debt=b['Gross carrying debt'][1]+t['Gross carrying debt'][1]*fx+new
        cash0=b['Cash'][1]+t['Cash'][1]*fx;cash=cash0
        shares={'atlas':28.5,'circuit':645.8/13.05,'glacier':2573}[id]
        issue={'atlas':200.74,'circuit':200,'glacier':202537/2573}[id];newshares=equity/issue;amort=(offer-td)*.20/10
        lever=[];acc=[]
        chk('Merger financing',10,2,uses);chk('Merger financing',15,2,0)
        for a,(x,y) in enumerate(zip(p,q)):
            s=d['synergy']*sy*min(1,(a+1)/3);eb=x[1]+y[1]*fx+s
            da=x[2]+y[2]*fx+amort;ebit=eb-da;interest=debt*(d['rate']+OVER[case][4]);pretax=ebit-interest;ni=pretax-max(0,pretax)*d['tax']
            eps=ni/(shares+newshares);base=x[7]/shares;accretion=eps/base-1 if base>0 else 'N/M'
            cfo=ni+da-x[12]-y[12]*fx;cap=x[13]+y[13]*fx+s*.1;div=max(0,ni)*(.78 if id=='glacier' else .25)
            repay=min(debt,cash+cfo-cap-div-cash0);debt-=repay;cash+=cfo-cap-div-repay;leverage=(debt-cash)/eb
            for r,val in {26:eb,28:ebit,29:interest,32:ni,34:eps,35:base,36:accretion,37:cfo,38:cap,39:div,40:repay,41:debt,42:cash,43:debt-cash,44:leverage,45:eb/interest,46:0}.items():chk('Merger financing',r,a+3,val)
            lever.append(leverage);acc.append(accretion)
        chk('Model checks',16,2,'PASS')
        errors=[(s.title,c.coordinate,c.value) for s in w for row in s for c in row if c.data_type=='e']
        assert not errors,errors
        out.append([id,case+1,offer,dvalue,acc[0],acc[-1],max(lever),lever[-1]])
    return total,out
if __name__=='__main__':
    root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
    case=int(sys.argv[2])-1 if len(sys.argv)>2 else 0
    n,results=verify(root,case)
    print(f'CASE {case+1}: {n} independently matched operating, debt, valuation and EPS cells; no cached formula errors.')
    for r in results:print(r)
