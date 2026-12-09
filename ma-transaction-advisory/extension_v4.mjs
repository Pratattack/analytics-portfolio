export function extendV4(w,id,d,data,h){
 const {sheet,header,put,formula,num,fmt,pf,mult}=h;
 const f=(s,r,c,v,n=fmt)=>{formula(s,r,c,v);num(s,r,c,n)};
 const inp=(s,r,c,v,n=fmt)=>{put(s,r,c,v);num(s,r,c,n);s.getCell(r-1,c-1).format.font={name:'Arial',color:'#0000CC',size:10}};
 const row=(s,r,a)=>a.forEach((v,k)=>put(s,r,k+1,v));
 let s=sheet(w,'Trading comparables','Dated market valuation references','Historical FY-end vendor ratios, not contemporaneous consensus or a current market quote.');
 if(id==='atlas'){
 header(s,4,['Reference','Low EV / EBITDA','High EV / EBITDA','Timing / basis']);
 row(s,5,['H&E adviser selected peer range']);f(s,5,2,"=MIN('Atlas evidence'!C31:C36)",mult);f(s,5,3,"=MAX('Atlas evidence'!C31:C36)",mult);put(s,5,4,'S-4 adviser 2025E; applies to contemporaneous 2025E H&E forecast');
 }else{
 header(s,4,['Company','FY25 EV / EBITDA','Ticker','Peer relevance','Source']);
 d.valuation_peers.forEach((z,i)=>{let r=5+i;put(s,r,1,z.name);inp(s,r,2,z.multiple,mult);put(s,r,3,z.ticker);put(s,r,4,z.rationale);put(s,r,5,'MKT'+(i+1));});
 let k=d.valuation_peers.length;put(s,12,1,'Peer low');f(s,12,2,'=MIN(B5:B'+(3+k)+')',mult);
 put(s,13,1,'Peer high');f(s,13,2,'=MAX(B5:B'+(3+k)+')',mult);
 put(s,14,1,'Peer median');f(s,14,2,'=MEDIAN(B5:B'+(3+k)+')',mult);
 put(s,15,1,'Target year-end EV (local)');inp(s,15,2,d.market_target_ev);
 put(s,16,1,'Target year-end equity (local)');inp(s,16,2,d.market_target_cap);
 put(s,17,1,'Target vendor EBITDA (implied)');f(s,17,2,'=B15/B'+(4+k));
 put(s,18,1,'Model offer equity premium to vendor market cap');f(s,18,2,"='Merger financing'!B7/(B16*Control!B11*'Forecast inputs'!$F$34)-1",pf);
 put(s,20,1,'Vendor implied denominator derived from rounded ratio; peer mix and lease policy unnormalized. Range is indicative, not fairness opinion.');
 }
 s.getRange('D:D').format.columnWidth=75;
 let v=sheet(w,'Valuation football field','Enterprise value range | buyer currency millions','Ranges compare distinct methods and assumptions; not a fairness opinion.');
 header(v,4,['Method','Low EV','High EV','Range width','Methodology']);
 row(v,5,['Standalone DCF']);f(v,5,2,"=MIN('Integrated valuation'!B23:D27)");f(v,5,3,"=MAX('Integrated valuation'!B23:D27)");put(v,5,5,'WACC / g sensitivity');
 row(v,6,['Trading comparables']);if(id==='atlas'){
 f(v,6,2,"='Trading comparables'!B5*'Atlas evidence'!B6");f(v,6,3,"='Trading comparables'!C5*'Atlas evidence'!B6");put(v,6,5,'2025E adviser multiples applied to H&E 2025E management EBITDA; forecast disclosed in S-4');
 }else{
 for(let [c,r] of [[2,12],[3,13]])f(v,6,c,"='Trading comparables'!B"+r+"*'Trading comparables'!B17*Control!B11*'Forecast inputs'!$F$34");put(v,6,5,'FY25 peer multiples on implied vendor FY25 target EBITDA');
 }
 row(v,7,['Sponsor ability to pay']);for(let [c,hurdle] of [[2,.22],[3,.18]])f(v,7,c,"=('Sponsor LBO'!G15/(1+"+hurdle+")^5+'Sponsor LBO'!B6)/(1+'Forecast inputs'!B24)");put(v,7,5,'18–22% hurdle IRR; conditional on debt availability');
 row(v,8,['Disclosed precedent reference']);if(id!=='atlas'){f(v,8,2,"='Market references'!D5*Control!B9*Control!B11*'Forecast inputs'!$F$34");f(v,8,3,'=B8');put(v,8,5,'One standalone disclosed point; unlike EBITDA basis; excludes post-synergy references');}else put(v,8,5,'Not a comparable precedent range; excluded');
 for(let [r,expr] of [[9,"='Merger financing'!B5"],[10,"='Value and thresholds'!B12"]]){put(v,r,1,r===9?'Screen offer EV':'Economic ceiling');f(v,r,2,expr);f(v,r,3,'=B'+r)}
 for(let r=5;r<=10;r++)if(id!=='atlas'||r!==8)f(v,r,4,'=C'+r+'-B'+r);
 v.getRange('E:E').format.columnWidth=85;
 // Formula-driven valuation range chart: white offset plus teal range. Points remain in numeric table.
 header(v,13,['Range','Offset to low','Range width']);
 for(let r=14;r<=16;r++){put(v,r,1,['DCF','Trading comps','Sponsor LBO'][r-14]);f(v,r,2,'=B'+(r-9));f(v,r,3,'=D'+(r-9));}
 const chart=v.charts.add('bar',v.getRange('A13:C16'));
 chart.setPosition('A19','G34');
 chart.title='Enterprise value ranges ('+(id==='glacier'?'CHF':'USD')+'m)';
 chart.apply({barOptions:{direction:'bar',grouping:'stacked'},titleTextStyle:{fontSize:12}});
 chart.series.items[0].fill='#FFFFFF';chart.series.items[1].fill='#00756F';chart.hasLegend=false;

 let p=sheet(w,'PPA allocation','Indicative opening purchase allocation','Scenario assumptions, not a fair value appraisal; Atlas actual purchase accounting is separately retained.');
 header(p,4,['Item','Buyer currency m','Basis']);
 row(p,5,['Equity consideration']);f(p,5,2,"='Merger financing'!B7");
 row(p,6,['Target reported net book equity']);f(p,6,2,"='Target operating'!B30*Control!B11*'Forecast inputs'!$F$34");
 row(p,7,['Intangible step-up']);f(p,7,2,"='Merger financing'!B20");put(p,7,3,'Assumed 20% of equity; no independent appraisal');
 row(p,8,['Customer relationships share']);inp(p,8,2,.6,pf);
 row(p,9,['Brand / other share']);f(p,9,2,'=1-B8',pf);
 row(p,10,['Customer relationship step-up']);f(p,10,2,'=B7*B8');
 row(p,11,['Brand / other step-up']);f(p,11,2,'=B7*B9');
 row(p,12,['PP&E and inventory step-up']);inp(p,12,2,0);put(p,12,3,'Zero assumed, not an assertion of fair value');
 row(p,13,['Deferred tax liability']);f(p,13,2,'=(B7+B12)*Control!B23');
 row(p,14,['Net identifiable book-equity proxy']);f(p,14,2,'=B6+B7+B12-B13');
 row(p,15,['Incremental goodwill residual']);f(p,15,2,'=B5-B14');put(p,15,3,'Increment over existing goodwill embedded in target book equity; negative needs reassessment');
 row(p,16,['PPA reconciliation']);f(p,16,2,'=B14+B15-B5');
 row(p,17,['Annual incremental amortization']);f(p,17,2,"='Merger financing'!B21");
 p.getRange('C:C').format.columnWidth=85;
 let debt=sheet(w,'Debt maturity evidence','Reported contractual obligations','Do not sum across companies in different currencies; source-specific principal versus securitization/put options.');
 header(debt,4,['Issuer','Due period','Amount (local m)','Currency','Instrument / definition','Source ID']);
 d.debt_disclosures.forEach((z,i)=>row(debt,i+5,z));debt.getRange('E:E').format.columnWidth=48;
 put(debt,25,1,'Atlas: actual combined FY25 schedule, not an original bid-date obligation. Circuit: WESCO periods retained as disclosed; Rexel excludes undrawn facilities.');
 put(debt,26,1,'Glacier: Danone principal schedule incl put options and hybrid; Nestlé complete contractual schedule not extracted. No assumed allocation of missing values.');
 let fin=sheet(w,'New debt tranches','Illustrative contractual financing alternatives','Standalone model of new debt only. Not actual issuance. Does not replace combined cash sweep.');
 header(fin,4,['Measure','Close',...Array.from({length:5},(_,i)=>d.base_year+i+1)]);
 row(fin,5,['New acquisition debt']);f(fin,5,2,"='Merger financing'!B11");
 row(fin,6,['Fixed bullet share']);inp(fin,6,2,.6,pf);
 row(fin,7,['Floating amortizing share']);f(fin,7,2,'=1-B6',pf);
 row(fin,8,['Fixed bullet opening']);f(fin,8,2,'=B5*B6');
 row(fin,9,['Floating opening']);f(fin,9,2,'=B5*B7');
 row(fin,10,['Annual floating amortization share']);inp(fin,10,2,.10,pf);
 row(fin,11,['Fixed coupon']);f(fin,11,2,'=Control!B16');
 row(fin,12,['Floating rate']);f(fin,12,2,"=Control!B16+'Forecast inputs'!$F$33+.005",pf);
 for(let i=1;i<=5;i++){let k='BCDEFG'[i],pr='BCDEFG'[i-1],c=i+2;
 f(fin,8,c,'='+pr+'8-'+k+'13');f(fin,9,c,'='+pr+'9-'+k+'14');f(fin,13,c,i===5?'='+pr+'8':'=0');f(fin,14,c,'=MIN('+pr+'9,$B$9*$B$10)');f(fin,15,c,'='+pr+'8*$B$11+'+pr+'9*$B$12');f(fin,16,c,'=SUM('+k+'13:'+k+'15)');f(fin,17,c,"='Merger financing'!"+k+"37-'Merger financing'!"+k+"38-'Merger financing'!"+k+"39");f(fin,18,c,'=MAX(0,'+k+'16-'+k+'17)');}
 ['Fixed bullet principal','Floating principal','New debt interest','New debt service','Combined cash flow after capex/dividend','Refinance gap before existing obligations'].forEach((z,i)=>put(fin,i+13,1,z));
 let cr=sheet(w,'Credit assessment','Credit pressure assessment','S&P framework: debt/EBITDA and FFO/debt core ratios; proxies unadjusted, not a formal agency rating.');
 header(cr,4,['Measure',...Array.from({length:5},(_,i)=>d.base_year+i+1)]);
 ['Gross carrying debt / EBITDA','FFO proxy (EBITDA – interest – cash taxes)','FFO / gross carrying debt','EBITDA / interest','Net leverage vs policy limit','Coverage vs policy limit'].forEach((z,i)=>put(cr,i+5,1,z));
 for(let i=0;i<5;i++){let k='CDEFG'[i],c=i+2,ref="'Merger financing'!"+k;f(cr,5,c,'='+ref+'41/'+ref+'26',mult);f(cr,6,c,'='+ref+'26-'+ref+'29-'+ref+'31');f(cr,7,c,'=IF('+ref+'41>0,'+'BCDEF'[i]+'6/'+ref+'41,0)',pf);f(cr,8,c,'='+ref+'45',mult);f(cr,9,c,'='+ref+'48',mult);f(cr,10,c,'='+ref+'49',mult);}
 header(cr,13,['Issuer / obligation','Disclosed rating','Date','Source','Caveat']);d.rating_evidence.forEach((z,i)=>row(cr,14+i,z));
 put(cr,18,1,'R2: sector business risk, liquidity, financial policy, adjustments and additional modifiers required beyond these ratios. No synthetic rating assigned.');
 let reg=sheet(w,'Regulatory remedies','Competition screening and remedy economics','Hypothetical local market assumptions only; actual market definitions and shares require diligence.');
 header(reg,4,['Scenario','Low overlap','Moderate','Severe']);
 const risk=[['Buyer share %',8,18,30],['Target share %',5,12,20],['Pre-deal HHI',1000,1650,2200],['Divested target revenue fraction',0,.08,.20],['Sale EV / lost EBITDA',8,7,5],['Synergy loss fraction',0,.25,.50],['Delay years',0,1,2],['Extra integration spend fraction',0,.25,.50]];
 risk.forEach((r,i)=>row(reg,i+5,r));
 for(let i=0;i<3;i++){let c=i+2,k='BCD'[i];
 f(reg,13,c,'=2*'+k+'5*'+k+'6');f(reg,14,c,'='+k+'7+'+k+'13');formula(reg,15,c,'=IF(AND('+k+'13>100,OR('+k+'14>1800,'+k+'5+'+k+'6>30)),"FLAG","NO FLAG")');
 f(reg,16,c,"='Target operating'!C6*Control!B11*'Forecast inputs'!$F$34*"+k+'8');f(reg,17,c,'='+k+'16*'+k+'9');f(reg,18,c,"='Integrated valuation'!B13*"+k+'8');f(reg,19,c,"='Value and thresholds'!B10*(1-"+k+'10)/(1+Control!B24)^'+k+'11');f(reg,20,c,"='Merger financing'!B8*"+k+'12');f(reg,21,c,"='Integrated valuation'!B13-"+k+'18+'+k+'17+'+k+"19-'Merger financing'!B5-'Merger financing'!B8-'Merger financing'!B9-"+k+'20');
 }
 ['Delta HHI','Post-deal HHI','US structural presumption screen','Year-one lost EBITDA','Illustrative divestiture EV proceeds','DCF value surrendered (pro rata proxy)','Remedy-adjusted synergy PV','Extra integration cash costs','Economic surplus after remedies'].forEach((z,i)=>put(reg,i+13,1,z));
 put(reg,23,1,'R1: US screening only; 2023 guidelines are not a decision. No actual market share, clearance probability or EU legal assessment represented.');
 put(reg,24,1,id==='atlas'?'Local rental branches, fleet types and geography; prospective thought experiment despite deal closing.':id==='circuit'?'Electrical distribution and procurement concentration; investigate overlap by country and channel.':'Infant nutrition, dairy and water; investigate product/channel/geographic market definition and buyer power.');
}
