import fs from 'node:fs';
import {extend} from './extend.mjs';
import path from 'node:path';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';
const root=process.argv[2];
const data=JSON.parse(fs.readFileSync(path.join(root,'deals.json')));
const labels=['Buyer revenue','Buyer EBITDA (definition varies)','Buyer net debt','Target revenue (local)','Target EBITDA (local)','Target net debt (local)','FX: buyer currency per target currency','Offer EV / target EBITDA','Debt funding share of equity price + integration','Run-rate EBITDA synergy (buyer currency)','Upfront integration cash cost','Incremental debt interest rate','Maximum net debt / EBITDA (screen)','Annual target sales growth','Target EBITDA margin','D&A / sales','Capex / sales','Incremental WC / revenue growth','Cash tax rate','WACC','Terminal growth'];
const keys=['buyer_sales','buyer_ebitda','buyer_debt','target_sales','target_ebitda','target_debt','fx','price_multiple','debt_pct','synergy','integration','rate','leverage_limit','growth','margin','da','capex','wc','tax','wacc','terminal_growth'];
const pct=new Set([8,11,13,14,15,16,17,18,19,20]);
const fmt='#,##0.0;(#,##0.0);–';
const pf='0.0%;(0.0%);–';
const mult='0.00"x"';
const put=(s,r,c,v)=>s.getCell(r-1,c-1).values=[[v]];
const formula=(s,r,c,v)=>{let x=s.getCell(r-1,c-1);x.formulas=[[v]];x.format.font={color:v.includes('!')?'#00804A':'#172B3C',name:'Arial',size:10};};
const sheet=(wb,n,title,sub)=>{let s=wb.worksheets.add(n);s.showGridLines=false; s.getRange('A:A').format.columnWidth=47;s.getRange('B:H').format.columnWidth=19;s.getRange('A1:H1').format.fill='#19344D';s.getRange('A1:H1').format.font={name:'Arial',size:14,bold:true,color:'#FFFFFF'};put(s,1,1,title);s.getRange('A1:H1').format.rowHeight=28;put(s,2,1,sub);s.getRange('A2:H2').format.font={name:'Arial',size:10,italic:true,color:'#546779'};return s;};
const header=(s,r,row)=>{s.getRangeByIndexes(r-1,0,1,row.length).values=[row];s.getRangeByIndexes(r-1,0,1,row.length).format.fill='#DBE7F0';s.getRangeByIndexes(r-1,0,1,row.length).format.font={name:'Arial',bold:true,size:10,color:'#19344D'};};
const num=(s,r,c,f=fmt)=>s.getCell(r-1,c-1).setNumberFormat(f);
for(const [id,d] of Object.entries(data)){
 const dir=path.join(root,id);fs.mkdirSync(dir,{recursive:true});
 const w=Workbook.create();
 let s=sheet(w,'Readme',d.title,'PRIVATE REVIEW | integrated development v0.2, not an investment recommendation');
 const lines=[d.status,d.date,d.unit,d.notes,'Control: change blue inputs and scenario multipliers.','Scenario: Base / Upside / Downside / Severe, all columns recalculate.','DCF: simplified target enterprise valuation, no historical cash flow reconciliation.','Historical: selected disclosed figures, not complete financial statements.','Atlas: audit of pre-deal inputs and later results (Atlas only).','Sources: primary-source register.','Forecast inputs: select case 1–4; integrated operating models, LBO, merger, thresholds and model checks.','Do not publish: five-year detailed spread, current comps, contractual debt, segment forecasts and external evidence pending.'];
 lines.forEach((line,i)=>put(s,4+i,1,line));s.getRange('A:A').format.columnWidth=115;
 s=sheet(w,'Control','Central assumptions',d.unit+' | blue = input, green = cross-sheet reference');
 header(s,4,['Input','Value','Classification']);
 keys.forEach((k,i)=>{let r=i+5;put(s,r,1,labels[i]);put(s,r,2,d[k]);put(s,r,3,i<=5?'Historical / proxy; see notes':'Independent scenario');s.getCell(r-1,2).format.font={name:'Arial',color:'#0000CC',size:10};num(s,r,2,pct.has(i)?pf:[7,12].includes(i)?mult:fmt);});
 put(s,27,1,d.notes);
 s=sheet(w,'Historical','Historical extracts','Reported figures, local currency millions; no missing-value interpolation');
 header(s,4,['Company','Metric','Year','Value','Currency','Source']);
 s.getRange('B:B').format.columnWidth=28;s.getRangeByIndexes(4,0,d.history.length,6).values=d.history;s.getRange('D5:D100').setNumberFormat(fmt);
 s=sheet(w,'Scenario','Transaction screen','Buyer currency millions | leverage is illustrative, not official credit rating');
 header(s,4,['Metric','Base','Upside','Downside','Severe']);
 const sc=[['Price multiple factor',1,.9,1.1,1.15],['Target EBITDA factor',1,1.05,.9,.75],['Synergy realization',1,1.2,.65,.35],['Integration cost factor',1,.8,1.3,1.6],['Interest rate add-on',0,-.005,.015,.03],['FX factor',1,1,id==='atlas'?1:.95,id==='atlas'?1:1.10]];
 sc.forEach((row,i)=>{s.getRangeByIndexes(4+i,0,1,5).values=[row];s.getRangeByIndexes(4+i,1,1,4).format.font={name:'Arial',color:'#0000CC',size:10};s.getRangeByIndexes(4+i,1,1,4).setNumberFormat(pf);});
 const out=['Target EBITDA translated / stressed','Target net debt translated','Offer enterprise value','Equity purchase price','Integration cash cost','Total uses','New debt','New equity / nondebt funding','Total sources','Sources less uses','Realized run-rate synergy','Combined EBITDA incl synergy','Pro forma net debt','Net leverage','Incremental annual interest','Max additional debt at leverage ceiling','Maximum debt funding share','Minimum synergy to meet leverage ceiling','Leverage headroom','PV synergy (after-tax; 1/3, 2/3, full)','DCF enterprise value','Economic surplus proxy (DCF + synergy PV - offer EV - integration)','Maximum EV at zero surplus proxy','Minimum synergy for zero surplus proxy'];
 out.forEach((v,i)=>put(s,12+i,1,v));
 for(let c=2;c<=5;c++){let l='ABCDE'[c-1];const f=[
 '=Control!B10*Control!B11*'+l+'10*'+l+'6',
 '=Control!B10*0+Control!B10*0+Control!B10*0+Control!B10*0', // overwritten below
 '=Control!B9*Control!B11*'+l+'10*Control!B12*'+l+'5',
 '='+l+'14-'+l+'13',
 '=Control!B15*'+l+'8',
 '='+l+'15+'+l+'16',
 '='+l+'17*Control!B13',
 '='+l+'17-'+l+'18',
 '='+l+'18+'+l+'19',
 '='+l+'20-'+l+'17',
 '=Control!B14*'+l+'7',
 '=Control!B6+'+l+'12+'+l+'22',
 '=Control!B7+'+l+'13+'+l+'18',
 '='+l+'24/'+l+'23',
 '='+l+'18*(Control!B16+'+l+'9)',
 '=MAX(0,Control!B17*'+l+'23-Control!B7-'+l+'13)',
 '=MIN(1,'+l+'27/'+l+'17)',
 '=MAX(0,'+l+'24/Control!B17-Control!B6-'+l+'12)',
 '=Control!B17-'+l+'25',
 '='+l+'22*(1-Control!B23)*(1/3/(1+Control!B24)+2/3/(1+Control!B24)^2+1/Control!B24/(1+Control!B24)^2)',
 '=DCF!B16*'+l+'10*'+l+'6',
 '='+l+'32+'+l+'31-'+l+'14-'+l+'16',
 '='+l+'32+'+l+'31-'+l+'16',' =MAX(0,('+l+'14+'+l+'16-'+l+'32)/((1-Control!B23)*(1/3/(1+Control!B24)+2/3/(1+Control!B24)^2+1/Control!B24/(1+Control!B24)^2)))'.trim()];
 f[0]='=Control!B9*Control!B11*'+l+'10*'+l+'6';f[1]='=Control!B10*Control!B11*'+l+'10';
 f.forEach((x,i)=>{formula(s,12+i,c,x);num(s,12+i,c,[25,30].includes(12+i)?mult:12+i===28?pf:fmt);});
 }
 s=sheet(w,'DCF','Target standalone DCF','Buyer currency millions | end-year convention; independent assumptions, not consensus');
 header(s,4,['Metric',...Array.from({length:5},(_,i)=>d.base_year+i+1)]);
 ['Revenue','EBITDA','D&A','EBIT','NOPAT','Capex','Incremental net working capital','Unlevered free cash flow','Discounted UFCF'].forEach((v,i)=>put(s,5+i,1,v));
 for(let c=2;c<=6;c++){const l='ABCDEF'[c-1],p='ABCDEF'[c-2];const prev=c===2?'Control!B8*Control!B11':p+'5';const f=['=('+prev+')*(1+Control!B18)','='+l+'5*Control!B19','='+l+'5*Control!B20','='+l+'6-'+l+'7','='+l+'8*(1-Control!B23)','='+l+'5*Control!B21','='+l+'5*Control!B22-('+prev+')*Control!B22','='+l+'9+'+l+'7-'+l+'10-'+l+'11','='+l+'12/(1+Control!B24)^'+(c-1)];f.forEach((v,i)=>{formula(s,i+5,c,v);num(s,i+5,c);});}
 put(s,15,1,'PV terminal value');formula(s,15,2,'=F12*(1+Control!B25)/(Control!B24-Control!B25)/(1+Control!B24)^5');
 put(s,16,1,'Enterprise value');formula(s,16,2,'=SUM(B13:F13)+B15'); num(s,15,2);num(s,16,2);
 put(s,17,1,'WACC minus terminal growth');formula(s,17,2,'=Control!B24-Control!B25');num(s,17,2,pf);
 if(id==='atlas'){
 s=sheet(w,'Atlas evidence','Bid and post-close evidence','Management forecasts disclosed in March 2025; subsequent results not known before bid');
 header(s,4,['H&E management forecast','2025E','2026E','2027E','2028E','2029E']);
 const rr=[['Revenue',1575,1813,2011,2232,2464],['Adjusted EBITDA',720,841,949,1066,1190],['Unlevered FCF',141,39,44,116,199]];
 s.getRangeByIndexes(4,0,3,6).values=rr;s.getRange('B5:F7').setNumberFormat(fmt);
 header(s,10,['Term / result','Value','Source']);
 let evidence=[['URI cash bid per share',92,'A6'],['Herc cash per share',78.75,'A4'],['Herc exchange ratio',0.1287,'A4'],['Herc reference share price',200.74,'A4'],['Herc consideration per share','formula','A4'],['Herc premium to URI','formula','A4'],['Target synergy run rate',300,'A5'],['Close leverage target',3.8,'A5'],['24-month leverage target (less than)',3,'A5'],['2025 revenue',4376,'A7'],['2025 adjusted EBITDA',1818,'A7'],['2025 net income',1,'A7'],['2026 Q3 net debt (rounded)',8000,'A8'],['2026 Q3 net leverage',3.90,'A8'],['Debt reduction needed at current EBITDA','formula','A8'],['Fairness DCF reference low / share',53.5,'A4'],['Fairness DCF reference high / share',102.5,'A4']];
 evidence.forEach((row,i)=>{let r=i+11;put(s,r,1,row[0]);if(row[1]!=='formula')put(s,r,2,row[1]);put(s,r,3,row[2]);num(s,r,2);});formula(s,15,2,'=B12+B13*B14');formula(s,16,2,'=B15/B11-1');num(s,16,2,pf);num(s,13,2,'0.0000');formula(s,25,2,'=B23-B19*(B23/B24)');
 header(s,30,['Adviser-selected peer','2024A/E EV/EBITDA','2025E EV/EBITDA']);s.getRange('A31:C36').values=[['United Rentals',8.2,7.9],['Ashtead',7.8,7.3],['Herc',6.0,5.5],['WillScot',9.7,9.5],['Custom Truck',10.4,9.4],['McGrath',9.9,9.6]];s.getRange('B31:C36').setNumberFormat(mult);
 header(s,39,['DCF exit multiple sensitivity','4.0x','5.0x','6.0x']);
 put(s,40,1,0.085);put(s,41,1,0.0925);put(s,42,1,0.10);s.getRange('A40:A42').setNumberFormat(pf);
 [4,5,6].forEach((x,i)=>{put(s,38,i+2,x);num(s,38,i+2,mult);});
 for(let r=40;r<=42;r++)for(let c=2;c<=4;c++){let l='ABCD'[c-1];formula(s,r,c,'=B7/(1+$A'+r+')^0.5+C7/(1+$A'+r+')^1.5+D7/(1+$A'+r+')^2.5+E7/(1+$A'+r+')^3.5+F7/(1+$A'+r+')^4.5+F6*'+l+'$38/(1+$A'+r+')^5');num(s,r,c);}
 put(s,44,1,'Illustrative EV from S-4 forecast, not exact adviser replication');
 s=sheet(w,'Atlas PPA','Actual preliminary purchase price allocation','FY2025 10-K note; USD millions, post-close only');
 header(s,4,['Acquisition accounting','USD m','Source']);
 const ppa=[['Cash',5],['Accounts receivable',187],['Other current assets',22],['Rental equipment',1781],['Property and equipment',288],['ROU lease assets',567],['Customer relationships',1190],['Total identifiable assets',null],['Current liabilities',182],['Operating lease liabilities',567],['Finance lease liabilities',7],['Deferred tax liabilities',651],['Net identifiable assets',null],['Goodwill',2183],['Net assets acquired',null],['Disclosed total acquisition price',4816],['Reconciliation check',null]];
 ppa.forEach((row,i)=>{put(s,5+i,1,row[0]);if(row[1]!==null)put(s,5+i,2,row[1]);put(s,5+i,3,'A9');num(s,5+i,2);});
 formula(s,12,2,'=SUM(B5:B11)');formula(s,17,2,'=B12-SUM(B13:B16)');formula(s,19,2,'=B17+B18');formula(s,21,2,'=B19-B20');
 header(s,24,['Actual financing raised / refinanced','USD m','Source']);
 const fin=[['Senior unsecured notes',2800],['Term loan facility',750],['New ABL borrowings',2500],['Prior ABL refinanced',1600],['Gross new borrowings',null],['New borrowings less prior ABL',null]];
 fin.forEach((row,i)=>{put(s,25+i,1,row[0]);if(row[1]!==null)put(s,25+i,2,row[1]);put(s,25+i,3,'A9 & FY25 annual report');num(s,25+i,2);});
 formula(s,29,2,'=SUM(B25:B27)');formula(s,30,2,'=B29-B28');

 }
 s=sheet(w,'Sources','Source register','Publication dates and periods; individual input definitions in Control and README');
 header(s,4,['ID','Source','Published','Period','URL']);s.getRange('B:B').format.columnWidth=42;s.getRange('E:E').format.columnWidth=110;s.getRangeByIndexes(4,0,d.sources.length,5).values=d.sources;
 extend(w,id,d,root,{sheet,header,put,formula,num,fmt,pf,mult});
 w.recalculate();
 const blob=await SpreadsheetFile.exportXlsx(w);await blob.save(path.join(dir,id+'_screening.xlsx'));
 console.log(id,'exported');
}
