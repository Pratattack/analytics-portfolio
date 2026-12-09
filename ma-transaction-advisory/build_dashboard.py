import json,pathlib
p=pathlib.Path(__file__).parent
data=json.loads((p/'deals.json').read_text())
spreads=json.loads((p/'financial_spreads.json').read_text())
js=(p/'integrated_dashboard.js').read_text()
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>M&A transaction simulator | research release v0.4</title><style>
*{box-sizing:border-box}body{margin:0;font:16px system-ui;color:#172b3c;background:#f2f5f8}main{max-width:1100px;margin:auto;padding:24px}h1{font-size:clamp(24px,4vw,38px);margin:8px 0}h2{font-size:19px}small,p{color:#546779}.controls,.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:20px 0}label,.tile{background:white;padding:14px;border:1px solid #d8e1ea;border-radius:8px;display:block}select,input{width:100%;margin-top:8px;font:inherit}output{font-weight:700;color:#1e537f}.tile strong{display:block;font-size:25px;margin-top:8px}table{border-collapse:collapse;width:100%;background:white}td,th{text-align:right;padding:12px;border-bottom:1px solid #ddd}td:first-child,th:first-child{text-align:left}.table{overflow:auto}.warn{color:#9b341f}footer{padding:16px 0;font-size:13px}button{padding:10px 18px;border:0;background:#19344d;color:white;border-radius:5px;cursor:pointer}
</style></head><body><main><small>INDEPENDENT PORTFOLIO RESEARCH • RESEARCH RELEASE V0.4</small><h1>Transaction decision simulator</h1><p>Five-year integrated forecasts. Scenario assumptions, not observed offers or official credit ratings. Monetary figures in buyer currency millions.</p><div class="controls">
<label>Case<select id="deal"><option value="atlas">Atlas — completed</option><option value="circuit">Circuit — hypothetical</option><option value="glacier">Glacier — hypothetical</option></select></label>
<label>Scenario<select id="scenario"><option>Base</option><option>Upside</option><option>Downside</option><option>Severe</option></select></label>
<label>Offer price factor <output id="priceV"></output><input id="price" type="range" min=".6" max="1.5" step=".01" value="1"></label>
<label>Debt funding <output id="debtV"></output><input id="debt" type="range" min="0" max="1" step=".01"></label>
<label>Synergy factor <output id="synergyV"></output><input id="synergy" type="range" min="0" max="2" step=".05" value="1"></label>
<label>Rate adjustment <output id="rateV"></output><input id="rate" type="range" min="-.02" max=".05" step=".0025" value="0"></label>
<label>WACC <output id="waccV"></output><input id="wacc" type="range" min=".05" max=".15" step=".0025"></label>
<label>Terminal growth <output id="gV"></output><input id="g" type="range" min="0" max=".04" step=".0025"></label>
</div><button id="reset">Reset controls</button><p id="status" role="status" aria-live="polite"></p><div class="metrics" id="metrics"></div><h2>Five-year merger forecast</h2><div class="table"><table><thead><tr><th>Year</th><th>Net debt</th><th>Net leverage</th><th>EPS change</th><th>Interest coverage</th><th>Deal ROIC</th></tr></thead><tbody id="rows"></tbody></table></div><footer>Model limitations: condensed historical balance sheets; debt repriced at one blended rate; assumed cash floor; simplified PPA and EPS; no live market data; regulatory remedies are in the workbook. Not a closing forecast or investment advice.</footer></main><script>'''
html+='const DATA='+json.dumps(data,separators=(',',':'))+';const SPREADS='+json.dumps(spreads,separators=(',',':'))+';'+js
html+='''
const $=id=>document.getElementById(id), pct=x=>(100*x).toFixed(1)+"%", amount=x=>x.toLocaleString("en-US",{maximumFractionDigits:0}),multi=x=>x.toFixed(2)+"x";
function reset(){let d=DATA[$("deal").value];for(const [k,v] of Object.entries({price:1,debt:d.debt_pct,synergy:1,rate:0,wacc:d.wacc,g:d.terminal_growth}))$(k).value=v;render()}
function render(){try{let id=$("deal").value, d=DATA[id],edits=Object.fromEntries(["price","debt","synergy","rate","wacc","g"].map(k=>[k,Number($(k).value)]));for(const [k,v] of Object.entries(edits))$(k+"V").textContent=k==="price"||k==="synergy"?multi(v):pct(v);let x=simulate(id,d,SPREADS[id],$("scenario").selectedIndex,edits);
$("metrics").innerHTML=[["Offer EV",amount(x.offer)],["Standalone DCF EV",amount(x.dcf)],["Economic surplus",amount(x.surplus)],["Maximum economic EV",amount(x.maxEV)],["Minimum run-rate EBITDA synergy",amount(x.minSynergy)],["Debt funding ceiling, pre-sweep",pct(x.maxDebtShare)],["Peak leverage",multi(x.maxLeverage)],["Year 5 EPS change",x.rows[4].acc===null?"N/M":pct(x.rows[4].acc)]].map(([k,v])=>'<div class="tile">'+k+'<strong>'+v+'</strong></div>').join("");
$("status").textContent=x.surplus<0||x.maxLeverage>x.policy?"Decision gates not met under these assumptions.":"Modeled value and leverage gates pass; evidence gate remains withheld.";$("status").className=x.surplus<0||x.maxLeverage>x.policy?"warn":"";
$("rows").innerHTML=x.rows.map(r=>"<tr>"+[r.year,amount(r.debt),multi(r.leverage),r.acc===null?"N/M":pct(r.acc),r.coverage===null?"N/M":multi(r.coverage),pct(r.roic)].map(v=>"<td>"+v+"</td>").join("")+"</tr>").join("");}catch(e){$("status").textContent=e.message;$("metrics").innerHTML="";$("rows").innerHTML=""}}
$("deal").addEventListener("change",reset);$("reset").addEventListener("click",reset);document.querySelectorAll("input,#scenario").forEach(el=>el.addEventListener("input",render));reset();
</script></body></html>'''
(p/'integrated_dashboard.html').write_text(html)
