function calculate(d) {
 const r0=d.target_sales*d.fx;let r=r0, pv=0, flow=0;
 for(let y=1;y<=5;y++){let next=r*(1+d.growth);flow=next*(d.margin-d.da)*(1-d.tax)+next*(d.da-d.capex)-(next-r)*d.wc;pv+=flow/(1+d.wacc)**y;r=next;}
 const dcf=pv+flow*(1+d.terminal_growth)/(d.wacc-d.terminal_growth)/(1+d.wacc)**5;
 const ev=d.target_ebitda*d.fx*d.price_multiple, td=d.target_debt*d.fx, uses=ev-td+d.integration;
 const newDebt=uses*d.debt_pct, ebitda=d.buyer_ebitda+d.target_ebitda*d.fx+d.synergy;
 const debt=d.buyer_debt+td+newDebt, w=d.wacc, sf=(1-d.tax)*(1/3/(1+w)+2/3/(1+w)**2+1/w/(1+w)**2);
 return {ev,dcf,leverage:debt/ebitda,maxDebtShare:Math.max(0,Math.min(1,(d.leverage_limit*ebitda-d.buyer_debt-td)/uses)),interest:newDebt*d.rate,surplus:dcf+d.synergy*sf-ev-d.integration,minSynergy:Math.max(0,(ev+d.integration-dcf)/sf),maxEV:dcf+d.synergy*sf-d.integration};
}
if(typeof module!=='undefined')module.exports={calculate};
