/* Integrated v0.2 analytics: same model as the workbook, not market data. */
function simulate(id,d,s,caseIndex=0,edits={}){
 const scenarios=[[1,1,1,1,0,1],[.9,1.05,1.2,.8,-.005,1],[1.1,.9,.65,1.3,.015,.95],[1.15,.75,.35,1.6,.03,1.1]];
 const [price,margin,sy,inte,rate,fxf]=scenarios[caseIndex],growth=[0,.015,-.02,-.05][caseIndex],capfac=[1,.95,1.1,1.2][caseIndex],wc=[1,.95,1.1,1.2][caseIndex];
 const fx=d.fx*(id==='atlas'?1:fxf),offer=d.target_ebitda*fx*d.price_multiple*price*(edits.price??1);
 const interest=d.rate+rate+(edits.rate??0),synergy=d.synergy*sy*(edits.synergy??1),wacc=edits.wacc??d.wacc,g=edits.g??d.terminal_growth, debtshare=edits.debt??d.debt_pct;
 if(!(wacc>g&&interest>=0&&debtshare>=0&&debtshare<=1&&offer>0))throw Error('Invalid financial assumptions: WACC must exceed terminal growth; nonnegative rate, positive offer and valid debt share required.');
 function op(p,target){
 const r=p.rows, v=k=>r[k]?.[1]??0; let revenue=v('Revenue'), debt=v('Gross carrying debt'),cash=v('Cash'),working=v('Receivables')+v('Inventory')-v('Trade payables');
 const rev0=revenue,ar=v('Receivables')/rev0,inv=v('Inventory')/rev0,ap=v('Trade payables')/rev0,minimum=cash;
 const grow=target?d.growth:({atlas:.04,circuit:.035,glacier:.025}[id]),m=target?d.margin:d.buyer_ebitda/d.buyer_sales,da=target?d.da:v('D&A')/rev0,cap=target?d.capex:(v('Gross cash capex')-v('Disposal proceeds'))/rev0;
 const rrate=(target?{atlas:.05,circuit:.04,glacier:.035}:{atlas:.063,circuit:.065,glacier:.03})[id]+rate;
 const div=target?.35:id==='glacier'?.78:.25;let result=[];const seg=d.segments[target?'target':'buyer'];let segSales=seg.map(z=>z.sales);
 for(let t=0;t<5;t++){segSales=segSales.map((v,i)=>v*(1+seg[i].volume+seg[i].price+growth));revenue=segSales.reduce((a,b)=>a+b,0);const ebitda=revenue*m*margin,dep=revenue*da,ebit=ebitda-dep,pre=ebit-debt*rrate,ni=pre-Math.max(0,pre)*d.tax;
 const next=revenue*((ar+inv)*wc-ap),delta=next-working;working=next;
 const capex=revenue*cap*capfac,cfo=ni+dep-delta,dividend=Math.max(0,ni)*div,repay=Math.min(debt,cash+cfo-capex-dividend-minimum);debt-=repay;cash+=cfo-capex-dividend-repay;
 result.push({revenue,ebitda,dep,ebit,ni,delta,capex,ufcf:ebit-Math.max(0,ebit)*d.tax+dep-capex-delta});}return result;
 }
 const b=op(s.buyer,false),t=op(s.target,true),dcf=t.reduce((p,y,i)=>p+y.ufcf*fx/(1+wacc)**(i+1),0)+t[4].ufcf*fx*(1+g)/(wacc-g)/(1+wacc)**5;
 const integration=d.integration*inte,fees=offer*.01,uses=offer-d.target_debt*fx+integration+fees,newDebt=uses*debtshare,newEquity=uses-newDebt;
 const shares={atlas:28.5,circuit:645.8/13.05,glacier:2573}[id],issue={atlas:200.74,circuit:200,glacier:202537/2573}[id],ppa=(offer-d.target_debt*fx)*.02;
 let debt=s.buyer.rows['Gross carrying debt'][1]+s.target.rows['Gross carrying debt'][1]*fx+newDebt,cash=s.buyer.rows.Cash[1]+s.target.rows.Cash[1]*fx,cashfloor=cash;const openingNet=debt-cash;
 let rows=[];
 for(let i=0;i<5;i++){const x=b[i],y=t[i],syn=synergy*Math.min(1,(i+1)/3),eb=x.ebitda+y.ebitda*fx+syn,da=x.dep+y.dep*fx+ppa,ebit=eb-da,inte=debt*interest,pre=ebit-inte,ni=pre-Math.max(0,pre)*d.tax;
 const eps=ni/(shares+newEquity/issue),stand=x.ni/shares,acc=stand>0?eps/stand-1:null,cfo=ni+da-x.delta-y.delta*fx,cap=x.capex+y.capex*fx+syn*.1,div=Math.max(0,ni)*(id==='glacier'?.78:.25),repay=Math.min(debt,cash+cfo-cap-div-cashfloor);debt-=repay;cash+=cfo-cap-div-repay;
 rows.push({year:d.base_year+i+1,ebitda:eb,leverage:(debt-cash)/eb,acc,eps,coverage:inte>0?eb/inte:null,roic:(y.ebit*fx+syn-ppa)*(1-d.tax)/(offer+integration+fees),debt:debt-cash});}
 const factor=(1-d.tax-.1)*(1/3/(1+wacc)+2/3/(1+wacc)**2+1/wacc/(1+wacc)**2);
 const pvSynergy=synergy*factor,surplus=dcf+pvSynergy-offer-integration-fees,maxEV=(dcf+pvSynergy-integration)/1.01,minSynergy=Math.max(0,(offer+integration+fees-dcf)/factor);
 const maxDebt=Math.max(0,d.leverage_limit*rows[0].ebitda-(openingNet-newDebt));
 return {offer,dcf,uses,newDebt,newEquity,rows,surplus,maxEV,minSynergy,maxDebtShare:Math.min(1,maxDebt/uses),maxLeverage:Math.max(...rows.map(x=>x.leverage)),policy:d.leverage_limit};
}
if(typeof module!=='undefined')module.exports={simulate};
