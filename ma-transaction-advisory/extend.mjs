// v0.2 extensions; invoked from build.mjs; all projections conditional and independently reproducible.
import fs from 'node:fs';
import path from 'node:path';
import {extendV4} from './extension_v4.mjs';
export function extend(w,id,d,root,h){
const {sheet,header,put,formula,num,fmt,pf,mult}=h;
const data=JSON.parse(fs.readFileSync(path.join(root,'financial_spreads.json')))[id];
const cols='BCDEFG';
const ca=(i)=>cols[i];
const f=(s,r,c,v,format=fmt)=>{formula(s,r,c,v);num(s,r,c,format)};
const inp=(s,r,c,v,format=fmt)=>{put(s,r,c,v);num(s,r,c,format);s.getCell(r-1,c-1).format.font={name:'Arial',color:'#0000CC',size:10};};
const ar=(s,rows,start=5)=>rows.forEach((v,i)=>put(s,start+i,1,v));
const years=Array.from({length:5},(_,i)=>d.base_year+i+1);
let s=sheet(w,'Financial actuals','Condensed financial-statement extracts','Reported historical values, local currency millions; missing values intentionally blank');
header(s,4,['Metric','Buyer prior','Buyer base','Target prior','Target base','Units / source']);
const metrics=['Revenue','Reported operating income','Reported net income','Net income common shareholders','Net interest expense','Tax expense','D&A','D&A incl impairment','Adjusted EBITDA','Operating cash flow','Gross cash capex','Disposal proceeds','Investing cash flow','Financing cash flow','FX / other cash movements','Cash','Receivables','Inventory','PP&E incl rental fleet','Intangibles','ROU assets','Trade payables','Total assets','Total liabilities','Total equity','Gross carrying debt','Diluted average shares','Basic average shares','Cash dividends','Recurring operating income','Underlying trading operating profit'];
const rowmap={};
metrics.forEach((m,i)=>{let r=i+5;rowmap[m]=r;put(s,r,1,m);[data.buyer,data.target].forEach((p,j)=>{let vals=p.rows[m]||[];vals.forEach((v,k)=>{if(v!==null)inp(s,r,2+j*2+k,v);});});});
put(s,37,1,'Buyer source');put(s,37,2,data.buyer.source);put(s,38,1,'Target source');put(s,38,2,data.target.source);put(s,39,1,'Periods');put(s,39,2,data.buyer.years[0]);put(s,39,3,data.buyer.years[1]);put(s,39,4,data.target.years[0]);put(s,39,5,data.target.years[1]);
put(s,40,1,'Historical BS reconciliation (if reported totals)');put(s,41,1,'Historical cash movement reconciliation (base year)');
for(let c=2;c<=5;c++){let l='BCDE'[c-2];let p=c<4?data.buyer:data.target;let k=(c-2)%2;if(p.rows['Total liabilities']?.[k]!=null)f(s,40,c,'='+l+'27-'+l+'28-'+l+'29');if(k===1&&p.rows['Investing cash flow']&&p.rows['Financing cash flow']){let prev='BCDE'[c-3];f(s,41,c,'='+l+'20-'+prev+'20-SUM('+l+'14,'+l+'17:'+l+'19)');}}
s.getRange('F:F').format.columnWidth=38;
let a=sheet(w,'Forecast inputs','Operating and transaction assumptions','Blue inputs are independent assumptions except linked historical calibration');
header(a,4,['Driver','Buyer','Target','Explanation']);
ar(a,['Revenue growth','EBITDA margin','D&A / revenue','Net asset investment / revenue','Cash tax rate','Interest rate on opening gross debt','Dividend payout ratio','Cash minimum / opening cash','Cash sweep share of excess','Scenario selector (1 base, 2 up, 3 down, 4 severe)','Share issue price (buyer currency)','Existing buyer shares (millions)','PPA intangible step-up / equity price','Useful life (years)','Sponsor entry debt / EBITDA','Sponsor exit multiple','Sponsor hurdle IRR','Required min EBITDA interest coverage','Merger cash funding share of uses','Acquisition fee / offer EV','Incremental annual maintenance capex / synergy']);
const buyer=data.buyer.rows,target=data.target.rows;
const bb=(m)=>buyer[m]?.[1],tt=(m)=>target[m]?.[1];
const get=(m,c)=>'\'Financial actuals\'!'+c+rowmap[m];
const div=(m,n,c)=>'='+get(m,c)+'/'+get(n,c);
inp(a,5,2,id==='atlas'?.04:id==='circuit'?.035:.025,pf);f(a,5,3,'=Control!B18',pf);
f(a,6,2,'=Control!B6/Control!B5',pf);f(a,6,3,'=Control!B19',pf);
f(a,7,2,div('D&A','Revenue','C'),pf);f(a,7,3,'=Control!B20',pf);
f(a,8,2,'=('+get('Gross cash capex','C')+'-'+(bb('Disposal proceeds')!=null?get('Disposal proceeds','C'):'0')+')/'+get('Revenue','C'),pf);f(a,8,3,'=Control!B21',pf);
f(a,9,2,'=Control!B23',pf);f(a,9,3,'=Control!B23',pf);
inp(a,10,2,id==='atlas'?.063:id==='circuit'?.065:.03,pf);inp(a,10,3,id==='atlas'?.05:id==='circuit'?.04:.035,pf);
inp(a,11,2,id==='glacier'?.78:.25,pf);inp(a,11,3,.35,pf);
inp(a,12,2,1,pf);inp(a,12,3,1,pf);inp(a,13,2,1,pf);inp(a,13,3,1,pf);
inp(a,14,2,Number(process.env.MA_CASE||1),'0');
if(id==='atlas')inp(a,15,2,200.74);else if(id==='glacier')inp(a,15,2,202537/2573);else inp(a,15,2,200);
if(bb('Diluted average shares'))f(a,16,2,'='+get('Diluted average shares','C'));else if(bb('Basic average shares'))f(a,16,2,'='+get('Basic average shares','C'));else f(a,16,2,'='+get('Net income common shareholders','C')+'/13.05');
inp(a,17,2,.20,pf);inp(a,18,2,10,'0');inp(a,19,2,4,mult);f(a,20,2,'=Control!B12',mult);inp(a,21,2,.20,pf);inp(a,22,2,3,mult);inp(a,23,2,0,pf);inp(a,24,2,.01,pf);inp(a,25,2,.10,pf);
a.getRange('D:D').format.columnWidth=90;
const notes=['Independent organic growth; target links original control','Adjusted/proxy margin; not GAAP earnings','Buyer historical D&A; target control','Net capex; rental disposal assumed at book value, remaining net cash capex capitalized','Assumed cash tax, no tax-loss benefit','Independent borrowing cost; no interest circularity','Assumed distribution policy, not management forecast','Cash floor as fraction of last reported cash','Debt paid from excess cash; shortage funded through draw','Integer 1–4; scenario sensitivity overlay','Atlas bid reference; Glacier FY25 market cap / basic avg shares proxy; Circuit $200 assumed, not market quote','Historical weighted average; Circuit inferred from common NI / reported diluted EPS','Illustrative PPA, not actual appraisal','Straight-line, zero residual','Independent sponsor leverage cap','Independent exit multiple linked to control','Independent hurdle','Illustrative policy, not rating methodology','Cash share of total uses; capped by available cash in merger','Incremental transaction costs funded at close','Assumed capital leakage from run-rate EBITDA synergy'];
notes.forEach((n,i)=>put(a,5+i,4,n));
header(a,28,['Scenario overlay','Base','Upside','Downside','Severe','Active']);
let overlays=[['Growth change',0,.015,-.02,-.05],['Margin factor',1,1.05,.9,.75],['Net capex factor',1,.95,1.1,1.2],['Working capital factor',1,.95,1.1,1.2],['Rate change',0,-.005,.015,.03],['FX factor',1,1,id==='atlas'?1:.95,id==='atlas'?1:1.10]];
overlays.forEach((r,i)=>{let n=29+i;put(a,n,1,r[0]);for(let j=1;j<5;j++)inp(a,n,j+1,r[j],pf);f(a,n,6,'=IF($B$14=1,B'+n+',IF($B$14=2,C'+n+',IF($B$14=3,D'+n+',E'+n+')))',pf);});
const segmentTotals=[];
for(let j=0;j<2;j++){
 const role=j?'target':'buyer', anchor=j?d.growth:({atlas:.04,circuit:.035,glacier:.025}[id]), ac=j?'C':'B';
 const sg=sheet(w,j?'Target segments':'Buyer segments',(j?d.target:d.buyer)+' revenue drivers','Reported base sales; independent price and volume/mix drivers; group margin remains consolidated.');
 header(sg,4,['Business / geography',d.base_year+'A',...years,'Volume / mix','Price','Evidence']);
 sg.getRange('J:J').format.columnWidth=90;
 d.segments[role].forEach((z,i)=>{
  let r=i+5;put(sg,r,1,z.name);inp(sg,r,2,z.sales);inp(sg,r,8,z.volume,pf);inp(sg,r,9,z.price,pf);put(sg,r,10,z.evidence);
  for(let k=1;k<=5;k++)f(sg,r,k+2,'='+ca(k-1)+r+"*(1+$H"+r+"+$I"+r+"+'Forecast inputs'!"+ac+"5-"+anchor+"+'Forecast inputs'!$F$29)");
 });
 const r=5+d.segments[role].length;segmentTotals.push(r);put(sg,r,1,'Total sales');for(let k=0;k<=5;k++)f(sg,r,k+2,'=SUM('+ca(k)+'5:'+ca(k)+(r-1)+')');
 put(sg,r+2,1,'Annual additive nominal growth; scenario and control delta applied uniformly. Segment margins remain group-level.');
}
const pn=['Buyer operating','Target operating'];
for(let j=0;j<2;j++){
 let p=data[j?'target':'buyer'],ch=j?'E':'C',ac=j?'C':'B';
 let q=sheet(w,pn[j],p===data.buyer?d.buyer+' standalone':d.target+' standalone','Condensed five-year integrated forecast; local currency millions; adjusted profitability proxy');
 header(q,4,['Metric',d.base_year+'A',...years]);
 const names=['Revenue','EBITDA proxy','D&A','EBIT','Interest on opening gross debt','Pretax income','Cash taxes','Net income proxy','Receivables','Inventory (if separately reported)','Trade payables','Net operating WC','Change in WC','Net asset investment','Cash flow from operations proxy','Cash before financing','Cash dividend','Debt sweep / (new draw)','Closing gross debt','Closing cash','PP&E + intangibles + ROU pool','Other assets (fixed)','Total assets','Other liabilities (fixed)','Total liabilities','Equity','Balance sheet check','Cash roll-forward check','Unlevered free cash flow'];
 ar(q,names);
 // anchor actual balance sheet; avoid silently zeroing omitted inventory: residual stays within other assets.
 let rr=p.rows;
 const bv=m=>rr[m]?.[1];
 f(q,5,2,'='+get('Revenue',ch));f(q,6,2,'=Control!'+(j?'B9':'B6'));
 if(bv('D&A')!=null)f(q,7,2,'='+get('D&A',ch));else f(q,7,2,'='+get('D&A incl impairment',ch));
 if(bv('Reported operating income')!=null)f(q,8,2,'='+get('Reported operating income',ch));
 if(bv('Net interest expense')!=null)f(q,9,2,'='+get('Net interest expense',ch));
 if(bv('Tax expense')!=null)f(q,11,2,'='+get('Tax expense',ch));
 f(q,12,2,'='+get(bv('Reported net income')!=null?'Reported net income':'Net income common shareholders',ch));
 for(const [r,m] of [[13,'Receivables'],[14,'Inventory'],[15,'Trade payables'],[23,'Gross carrying debt'],[24,'Cash'],[27,'Total assets'],[30,'Total equity']]) if(bv(m)!=null)f(q,r,2,'='+get(m,ch));
 if(bv('Inventory')==null)put(q,14,2,0); // unavailable / embedded in other assets, not reported zero
 f(q,16,2,'=B13+B14-B15');
 f(q,18,2,'='+get('Gross cash capex',ch)+(bv('Disposal proceeds')!=null?'-'+get('Disposal proceeds',ch):''));
 f(q,19,2,'='+get('Operating cash flow',ch));
 f(q,25,2,'='+['PP&E incl rental fleet','Intangibles','ROU assets'].filter(m=>bv(m)!=null).map(m=>get(m,ch)).join('+'));
 f(q,26,2,'=B27-B24-B13-B14-B25');
 if(bv('Total liabilities')!=null)f(q,29,2,'='+get('Total liabilities',ch));else f(q,29,2,'=B27-B30'); // reported assets/equity, derived liabilities
 f(q,28,2,'=B29-B15-B23');f(q,31,2,'=B27-B29-B30');
 for(let i=1;i<=5;i++){let l=ca(i),pr=ca(i-1),c=i+2;
 const A=(r)=>"'Forecast inputs'!"+ac+r;
 const S=(r)=>"'Forecast inputs'!$F$"+r;
 const ff={5:"='"+(j?'Target segments':'Buyer segments')+"'!"+l+segmentTotals[j],6:'='+l+'5*'+A(6)+'*'+S(30),7:'='+l+'5*'+A(7),8:'='+l+'6-'+l+'7',9:'='+pr+'23*('+A(10)+'+'+S(33)+')',10:'='+l+'8-'+l+'9',11:'=MAX(0,'+l+'10)*'+A(9),12:'='+l+'10-'+l+'11',13:'='+l+'5*$B$13/$B$5*'+S(32),14:'='+l+'5*$B$14/$B$5*'+S(32),15:'='+l+'5*$B$15/$B$5',16:'='+l+'13+'+l+'14-'+l+'15',17:'='+l+'16-'+pr+'16',18:'='+l+'5*'+A(8)+'*'+S(31),19:'='+l+'12+'+l+'7-'+l+'17',20:'='+pr+'24+'+l+'19-'+l+'18',21:'=MAX(0,'+l+'12)*'+A(11),22:'=IF('+l+'20-'+l+'21<$B$24*'+A(12)+','+l+'20-'+l+'21-$B$24*'+A(12)+',MIN('+pr+'23,('+l+'20-'+l+'21-$B$24*'+A(12)+')*'+A(13)+'))',23:'='+pr+'23-'+l+'22',24:'='+l+'20-'+l+'21-'+l+'22',25:'='+pr+'25+'+l+'18-'+l+'7',26:'='+pr+'26',27:'=SUM('+l+'24:'+l+'26)+'+l+'13+'+l+'14',28:'='+pr+'28',29:'='+l+'15+'+l+'23+'+l+'28',30:'='+pr+'30+'+l+'12-'+l+'21',31:'='+l+'27-'+l+'29-'+l+'30',32:'='+l+'24-'+pr+'24-'+l+'19+'+l+'18+'+l+'21+'+l+'22',33:'='+l+'8-MAX(0,'+l+'8)*'+A(9)+'+'+l+'7-'+l+'18-'+l+'17'};
 Object.entries(ff).forEach(([r,v])=>f(q,+r,c,v));
 }
 put(q,35,1,'Scope: income proxy excludes unusual/other items; no acquisitions, FX or OCI forecast. Other assets/liabilities held fixed.');
 put(q,36,1,'Missing inventory (Herc only) is embedded in residual other assets; zero used solely as presentation allocation.');
 put(q,37,1,'Cash sweep uses opening gross carrying debt and minimum cash. Pool includes goodwill-free intangibles/ROU where separately reported.');
 if(id==='glacier'&&j)put(q,38,1,'Danone reported intangibles include goodwill; modeled pool therefore includes goodwill, with no separate impairment forecast.');
}
let v=sheet(w,'Integrated valuation','Target valuation triangulation','DCF linked to integrated target operating model; sponsor screen and multiple references below');
header(v,4,['Metric',...years]);
ar(v,['Target UFCF translated','PV of UFCF','Discount factor','Terminal growth','WACC']);
for(let i=0;i<5;i++){let l='BCDEF'[i],k='CDEFG'[i];f(v,5,i+2,"='Target operating'!"+k+'33*Control!B11*\'Forecast inputs\'!$F$34');f(v,6,i+2,'='+l+'5*'+l+'7');f(v,7,i+2,'=1/(1+Control!B24)^'+(i+1));f(v,8,i+2,'=Control!B25',pf);f(v,9,i+2,'=Control!B24',pf)}
ar(v,['Terminal value (growth)','Present value of terminal','DCF enterprise value','Target net debt (screen)','DCF equity value','Offer enterprise value (active)','Value gap vs offer','PV terminal / EV'],11);
f(v,11,2,'=F5*(1+Control!B25)/(Control!B24-Control!B25)');f(v,12,2,'=B11*F7');f(v,13,2,'=SUM(B6:F6)+B12');f(v,14,2,'=Control!B10*Control!B11*\'Forecast inputs\'!$F$34');f(v,15,2,'=B13-B14');f(v,16,2,"='Merger financing'!B5");f(v,17,2,'=B13-B16');f(v,18,2,'=B12/B13',pf);
header(v,21,['WACC / terminal growth', '1.0%','2.0%','3.0%']);
[.01,.02,.03].forEach((x,i)=>inp(v,22,i+2,x,pf));
for(let r=23;r<=27;r++){f(v,r,1,'=Control!B24+'+((r-25)*.005),pf);for(let j=0;j<3;j++){let l='BCD'[j];f(v,r,j+2,'=B5/(1+$A'+r+')+C5/(1+$A'+r+')^2+D5/(1+$A'+r+')^3+E5/(1+$A'+r+')^4+F5/(1+$A'+r+')^5+F5*(1+'+l+'$22)/($A'+r+'-'+l+'$22)/(1+$A'+r+')^5')}}
put(v,29,1,'Reverse valuation: terminal growth required (given forecast cash flows and WACC)');
f(v,29,2,'=(((B16-SUM(B6:F6))/F7)*Control!B24-F5)/(((B16-SUM(B6:F6))/F7)+F5)',pf);
put(v,30,1,'Reverse growth is algebraic, not necessarily economically feasible; applies only with positive terminal cash flow.');
let lbo=sheet(w,'Sponsor LBO','Financial sponsor ability to pay','Illustrative five-year debt sweep, no refinancing or interim dividends; debt capacity and hurdle independently assumed');
header(lbo,4,['Metric','Entry',...years]);
ar(lbo,['Entry / exit EV','Initial debt / closing debt','Initial sponsor equity / exit proceeds','EBITDA','UFCF','Interest on opening LBO debt','After-tax interest','Cash available for debt sweep','Debt repayment / (draw)','Accumulated cash','Exit equity value','MOIC','IRR','Hurdle IRR','Maximum sponsor equity at hurdle','Sponsor maximum EV (ex fees)','Maximum EV incl fees','Funding shortfall flag']);
f(lbo,5,2,"='Merger financing'!B5");f(lbo,6,2,"=Control!B9*Control!B11*\'Forecast inputs\'!$F$34*'Forecast inputs'!B19");f(lbo,7,2,'=B5*(1+\'Forecast inputs\'!B24)-B6');f(lbo,8,2,'=Control!B9*Control!B11*\'Forecast inputs\'!$F$34');put(lbo,14,2,0);
for(let i=1;i<=5;i++){let k=ca(i),p=ca(i-1),c=i+2;f(lbo,8,c,"='Target operating'!"+k+'6*Control!B11*\'Forecast inputs\'!$F$34');f(lbo,9,c,"='Target operating'!"+k+'33*Control!B11*\'Forecast inputs\'!$F$34');f(lbo,10,c,'='+p+'6*(Control!B16+\'Forecast inputs\'!$F$33)');f(lbo,11,c,'='+k+'10*(1-Control!B23)');f(lbo,12,c,'='+k+'9-'+k+'11');f(lbo,13,c,'=MIN('+p+'6,'+k+'12)');f(lbo,6,c,'='+p+'6-'+k+'13');f(lbo,14,c,'='+p+'14+MAX(0,'+k+'12-'+k+'13)');}
f(lbo,5,7,"=G8*'Forecast inputs'!B20");f(lbo,15,7,'=G5-G6+G14');f(lbo,7,7,'=G15');f(lbo,16,7,'=G15/B7',mult);f(lbo,17,7,'=(G15/B7)^(1/5)-1',pf);f(lbo,18,7,"='Forecast inputs'!B21",pf);f(lbo,19,7,'=G15/(1+G18)^5');f(lbo,20,7,'=G19+B6');f(lbo,21,7,"=G20/(1+'Forecast inputs'!B24)");f(lbo,22,7,'=IF(MIN(C12:G12)<0,1,0)','0');
put(lbo,24,1,'Negative cash available creates additional debt draws; funding flag means sponsor may need equity and IRR is conditional.');
let m=sheet(w,'Merger financing','Merger financing and EPS economics','Full-year illustrative run-rate deal; buyer currency millions; not reported pro forma');
header(m,4,['Metric','At close',...years]);
ar(m,['Offer EV','Target net debt (screen)','Equity purchase consideration','Upfront integration cash cost','Transaction fees','Total uses','Debt funding','Cash funding','New shares value','Total sources','Sources / uses check','Issued shares','Opening combined financial debt (carrying)','Opening combined cash','Opening net debt (carrying basis)','Intangible step-up','Annual PPA amortization','Combined sales','Standalone buyer EBITDA','Standalone target EBITDA translated','Realized EBITDA synergies','Combined EBITDA','D&A + PPA amortization','Combined EBIT','Interest on opening combined debt','Pretax profit','Tax','Net income proxy','Combined weighted shares','Combined EPS','Standalone buyer EPS','EPS accretion / dilution','Operating cash flow proxy','Net capex incl synergy capital leakage','Cash dividend','Debt repayment / (draw)','Debt closing','Cash closing','Net debt','Net leverage','EBITDA / cash interest','Cash flow check','Incremental deal ROIC proxy','Net leverage policy headroom','Coverage policy headroom']);
const deal= "'Forecast inputs'!";
const scen=(r)=>'=IF('+deal+'B14=1,Scenario!B'+r+',IF('+deal+'B14=2,Scenario!C'+r+',IF('+deal+'B14=3,Scenario!D'+r+',Scenario!E'+r+')))';
f(m,5,2,scen(14));f(m,6,2,scen(13));f(m,7,2,'=B5-B6');f(m,8,2,scen(16));f(m,9,2,'=B5*'+deal+'B24');f(m,10,2,'=SUM(B7:B9)');f(m,11,2,'=B10*Control!B13');f(m,12,2,"=MIN(B10*'Forecast inputs'!B23,'Buyer operating'!B24,B10-B11)");f(m,13,2,'=B10-B11-B12');f(m,14,2,'=SUM(B11:B13)');f(m,15,2,'=B14-B10');f(m,16,2,'=B13/'+deal+'B15');f(m,17,2,"='Buyer operating'!B23+'Target operating'!B23*Control!B11*\'Forecast inputs\'!$F$34+B11");f(m,18,2,"='Buyer operating'!B24+'Target operating'!B24*Control!B11*\'Forecast inputs\'!$F$34-B12");f(m,19,2,'=B17-B18');f(m,20,2,'=B7*'+deal+'B17');f(m,21,2,'=B20/'+deal+'B18');f(m,41,2,'=B17');f(m,42,2,'=B18');f(m,43,2,'=B19');
for(let i=1;i<=5;i++){let k=ca(i),p=ca(i-1),c=i+2;let B=(r)=>"'Buyer operating'!"+k+r,T=(r)=>"'Target operating'!"+k+r;
const rsy="IF("+deal+"B14=1,Scenario!B22,IF("+deal+"B14=2,Scenario!C22,IF("+deal+"B14=3,Scenario!D22,Scenario!E22)))";
let ff={22:'='+B(5)+'+'+T(5)+'*Control!B11*\'Forecast inputs\'!$F$34',23:'='+B(6),24:'='+T(6)+'*Control!B11*\'Forecast inputs\'!$F$34',25:'='+rsy+'*MIN(1,'+i+'/3)',26:'=SUM('+k+'23:'+k+'25)',27:'='+B(7)+'+'+T(7)+'*Control!B11*\'Forecast inputs\'!$F$34+$B$21',28:'='+k+'26-'+k+'27',29:'='+p+'41*(Control!B16+'+deal+'$F$33)',30:'='+k+'28-'+k+'29',31:'=MAX(0,'+k+'30)*Control!B23',32:'='+k+'30-'+k+'31',33:'='+deal+'B16+$B$16',34:'='+k+'32/'+k+'33',35:'='+B(12)+'/'+deal+'B16',36:'=IF('+k+'35>0,'+k+'34/'+k+'35-1,"N/M")',37:'='+k+'32+'+k+'27-'+B(17)+'-'+T(17)+'*Control!B11*\'Forecast inputs\'!$F$34',38:'='+B(18)+'+'+T(18)+'*Control!B11*\'Forecast inputs\'!$F$34+'+k+'25*'+deal+'B25',39:'=MAX(0,'+k+'32)*'+deal+'B11',40:'=MIN('+p+'41,'+p+'42+'+k+'37-'+k+'38-'+k+'39-$B$18)',41:'='+p+'41-'+k+'40',42:'='+p+'42+'+k+'37-'+k+'38-'+k+'39-'+k+'40',43:'='+k+'41-'+k+'42',44:'='+k+'43/'+k+'26',45:'='+k+'26/'+k+'29',46:'='+k+'42-'+p+'42-'+k+'37+'+k+'38+'+k+'39+'+k+'40',47:'=('+T(8)+'*Control!B11*\'Forecast inputs\'!$F$34+'+k+'25-$B$21)*(1-Control!B23)/($B$5+$B$8+$B$9)',48:'=Control!B17-'+k+'44',49:'='+k+'45-'+deal+'B22'};
Object.entries(ff).forEach(([r,x])=>f(m,+r,c,x,[36,47].includes(+r)?pf:[44,45,48,49].includes(+r)?mult:fmt));
}
put(m,51,1,'All existing debt repriced at assumed blended acquisition rate; not contractual schedule. PPA is hypothetical, not actual Atlas accounting.');
put(m,52,1,'FX: constant active assumed rate applied to operating and financing build; not period-specific FX forecast. EPS proxy omits NCI, buybacks, goodwill impairment.');
put(m,53,1,'Negative or zero standalone EPS: accretion shown as N/M; use absolute EPS.');
let ch=sheet(w,'Model checks','Model integrity checks','Zero tolerance checks are separate from conditional risk hurdles; forecast not certified');
header(ch,4,['Check','Value','Interpretation']);
ar(ch,['Sources less uses','Buyer max balance sheet imbalance','Target max balance sheet imbalance','Buyer max cash rollforward error','Target max cash rollforward error','Merger max cash rollforward error','WACC less terminal growth','Scenario selector valid','LBO funding shortfall flag','Min merger leverage headroom','Min merger coverage headroom','Model math check','Evidence readiness']);
f(ch,5,2,"='Merger financing'!B15");for(let [r,n,row] of [[6,'Buyer operating',31],[7,'Target operating',31],[8,'Buyer operating',32],[9,'Target operating',32],[10,'Merger financing',46]])f(ch,r,2,'=MAX(ABS(\''+n+'\'!C'+row+'),ABS(\''+n+'\'!D'+row+'),ABS(\''+n+'\'!E'+row+'),ABS(\''+n+'\'!F'+row+'),ABS(\''+n+'\'!G'+row+'))');
f(ch,11,2,'=Control!B24-Control!B25',pf);f(ch,12,2,"=IF(AND('Forecast inputs'!B14>=1,'Forecast inputs'!B14<=4,MOD('Forecast inputs'!B14,1)=0),1,0)",'0');f(ch,13,2,"='Sponsor LBO'!G22",'0');f(ch,14,2,"=MIN('Merger financing'!C48:G48)",mult);f(ch,15,2,"=MIN('Merger financing'!C49:G49)",mult);formula(ch,16,2,'=IF(AND(MAX(ABS(B5),B6,B7,B8,B9,B10)<0.001,B11>0,B12=1),"PASS","FAIL")');put(ch,17,2,'WITHHELD');put(ch,17,3,'Historical scope, observed comps, official rating method and regulatory diligence outstanding');
let sum=sheet(w,'Decision review','Executive decision dashboard','Illustrative independent forecasts; not investment advice; publication withheld');
header(sum,4,['Measure','Modeled value','Interpretation']);
ar(sum,['Offer EV','Target integrated DCF EV','Offer premium to DCF','Sponsor ability to pay EV','Minimum leverage headroom','Year 1 EPS change','Year 5 EPS change','Year 5 net leverage','Year 5 deal ROIC','Math checks','Evidence gate']);
const ff={5:"='Merger financing'!B5",6:"='Integrated valuation'!B13",7:'=B5/B6-1',8:"='Sponsor LBO'!G21",9:"='Model checks'!B14",10:"='Merger financing'!C36",11:"='Merger financing'!G36",12:"='Merger financing'!G44",13:"='Merger financing'!G47",14:"='Model checks'!B16"};
for(let [r,x] of Object.entries(ff)){if(+r===14)formula(sum,+r,2,x);else f(sum,+r,2,x,[7,10,11,13].includes(+r)?pf:[9,12].includes(+r)?mult:fmt)}
put(sum,15,2,'WITHHELD');put(sum,17,1,'Decision: no offer authorization until assumptions and market evidence validated. Finance and valuation are conditional.');
put(sum,18,1,'Separate legacy static screen retained for comparability with v0.1. Integrated DCF and merger projections may differ from static screen.');
// Reported dated reference transactions. Never treat post-synergy multiples as standalone.
let cp=sheet(w,'Market references','Transaction and trading valuation references','Disclosed historical references only; no current quote or consensus implied');
header(cp,4,['Transaction / reference','Year','EV (USD m)','Standalone EV/EBITDA','Post-synergy multiple','Source / definition']);
if(id==='atlas'){
 put(cp,5,1,'H&E adviser-selected historical peer range');put(cp,5,2,2025);
 f(cp,5,4,"=MIN('Atlas evidence'!C31:C36)",mult);put(cp,5,6,'S-4 2025E, low');
 put(cp,6,1,'H&E adviser-selected historical peer range');put(cp,6,2,2025);f(cp,6,4,"=MAX('Atlas evidence'!C31:C36)",mult);put(cp,6,6,'S-4 2025E, high');
}else if(id==='circuit'){
 ['WESCO / Anixter',2020,4500,9.9,6.9,'C8; 2019E consensus'].forEach((x,i)=>put(cp,5,i+1,x));
 ['Rexel / GCG',2026,1400,'Not disclosed','<8x','C9; 2026E EBITDAaL with synergies'].forEach((x,i)=>put(cp,6,i+1,x));
}else{
 ['Danone / WhiteWave',2016,12500,21.2,14,'G15; 2016E consensus; ~14x with synergies'].forEach((x,i)=>put(cp,5,i+1,x));
}
num(cp,5,3);num(cp,5,4,mult);num(cp,5,5,mult);
put(cp,9,1,'Comparability');put(cp,9,2,id==='atlas'?'H&E fleet mix, utilization and capex intensity differ across listed peers.':id==='circuit'?'Anixter is a same-acquirer historical deal; GCG includes synergies, and EBITDAaL differs from EBITDA.':'WhiteWave was a growth-focused plant-based deal; not a clean benchmark for Danone at current scale.');
put(cp,10,1,'Required next evidence');put(cp,10,2,'Current dated share prices, fully diluted shares, debt/lease normalization and multiple peers. Do not use these rows as a fairness range.');
cp.getRange('F:F').format.columnWidth=60;
let br=sheet(w,'Value and thresholds','Economic value creation and break-even','Incremental synergy cash flow discounted separately; analyst hurdle, not an official rating');
header(br,4,['Measure','Value','Method']);
ar(br,['Target DCF EV','Offer EV','Upfront integration','Transaction fees','Synergy steady-state EBITDA','PV synergy value net of tax and capex','Economic surplus / (shortfall)','Maximum economic offer EV','Minimum steady-state EBITDA synergies','Year 1 leverage','Maximum illustrative year 1 borrowing','Maximum debt share (before sweep)','Year 5 deal ROIC less WACC'],5);
f(br,5,2,"='Integrated valuation'!B13");f(br,6,2,"='Merger financing'!B5");f(br,7,2,"='Merger financing'!B8");f(br,8,2,"='Merger financing'!B9");f(br,9,2,"='Merger financing'!E25");f(br,10,2,"=B9*(1-Control!B23-'Forecast inputs'!B25)*(1/3/(1+Control!B24)+2/3/(1+Control!B24)^2+1/Control!B24/(1+Control!B24)^2)");f(br,11,2,'=B5+B10-B6-B7-B8');f(br,12,2,"=(B5+B10-B7)/(1+'Forecast inputs'!B24)");f(br,13,2,"=MAX(0,(B6+B7+B8-B5)/((1-Control!B23-'Forecast inputs'!B25)*(1/3/(1+Control!B24)+2/3/(1+Control!B24)^2+1/Control!B24/(1+Control!B24)^2)))");
f(br,14,2,"='Merger financing'!C44",mult);
f(br,15,2,"=MAX(0,Control!B17*'Merger financing'!C26-('Merger financing'!B19-'Merger financing'!B11))");
f(br,16,2,"=MIN(1,B15/'Merger financing'!B10)",pf);
f(br,17,2,"='Merger financing'!G47-Control!B24",pf);
put(br,19,1,'Economic ceiling assumes perpetual synergy after three-year ramp; ignores revenue cannibalization, delay and asset sales.');
put(br,20,1,'Debt ceiling is conservative pre-sweep headroom at year-one EBITDA; interest and equity issuance feedback not solved.');
put(br,21,1,'No target premium to market is asserted; offer EV is illustrative except Atlas announcement reference.');

const full=JSON.parse(fs.readFileSync(path.join(root,'five_year_extracts.json'))).filter(r=>r[0]===id);
for(let role of ['buyer','target']){
 let hist=sheet(w,role==='buyer'?'Buyer 5Y extracts':'Target 5Y extracts',role==='buyer'?d.buyer+' five-year financial extracts':d.target+' five-year financial extracts','Local currency millions. Blank means not extracted. Amounts retain issuer definitions.');
 const hs=Array.from({length:5},(_,i)=>d.base_year-4+i);
 header(hist,4,['Metric',...hs,'Reporting basis']);
 const pool=full.filter(r=>r[1]===role);const ordered=['Revenue','Reported operating income','Reported net income','Adjusted EBITDA','Operating cash flow','Gross cash capex','Disposal proceeds','Investing cash flow','Financing cash flow','Cash','Receivables','Inventory','PP&E incl rental fleet','Trade payables','Total assets','Total liabilities','Total equity','Gross carrying debt'];
 let names=[...new Set([...ordered,...pool.map(r=>r[4])])];let idx={};
 names.forEach((key,j)=>{let row=j+5;idx[key]=row;put(hist,row,1,key);hs.forEach((yr,k)=>{let z=pool.find(r=>r[3]===yr&&r[4]===key);if(z)inp(hist,row,k+2,z[5]);});});
 let r=5+names.length+1;put(hist,r,1,'BS equality (when all 3 reported)');put(hist,r+1,1,'Operating cash flow / revenue');
 for(let k=0;k<5;k++){
 let c='BCDEF'[k],yr=hs[k];if(['Total assets','Total liabilities','Total equity'].every(key=>pool.some(z=>z[3]===yr&&z[4]===key)))f(hist,r,k+2,'='+c+idx['Total assets']+'-'+c+idx['Total liabilities']+'-'+c+idx['Total equity']);
 if(['Revenue','Operating cash flow'].every(key=>pool.some(z=>z[3]===yr&&z[4]===key)))f(hist,r+1,k+2,'='+c+idx['Operating cash flow']+'/'+c+idx['Revenue'],pf);
 }
 put(hist,r+3,1,'Source IDs are in five_year_extracts.csv; sources are recorded per metric and fiscal year.');
 put(hist,r+4,1,'No blanks are treated as zero in these historical worksheets.');
}

extendV4(w,id,d,data,h);
}
