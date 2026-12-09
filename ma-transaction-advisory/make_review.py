import pathlib,json,openpyxl,csv,sys
from verify_integrated import verify
p=pathlib.Path(__file__).parent
d=json.loads((p/'deals.json').read_text())
out={}
for id,x in d.items():
 w=openpyxl.load_workbook(p/id/f'{id}_screening.xlsx',data_only=True)
 def cells(s,a,b,c=2):return [w[s].cell(r,c).value for r in range(a,b+1)]
 v=dict(zip(cells('Value and thresholds',5,17,1),cells('Value and thresholds',5,17)))
 s=dict(zip(cells('Decision review',5,15,1),cells('Decision review',5,15)))
 ops={k:[dict(zip(cells(k,5,33,1),cells(k,5,33,c))) for c in range(3,8)] for k in ['Buyer operating','Target operating']}
 merger=[dict(zip(cells('Merger financing',22,49,1),cells('Merger financing',22,49,c))) for c in range(3,8)]
 out[id]={'thresholds':v,'decision':s,'ops':ops,'merger':merger,'historical':x['history'],'sources':x['sources'],'terms':dict(zip(cells('Merger financing',5,21,1),cells('Merger financing',5,21))),'scenarios':[], 'v4':{'football':[[w['Valuation football field'].cell(r,c).value for c in range(1,4)] for r in range(5,11)],'remedy':[w['Regulatory remedies'].cell(21,c).value for c in range(2,5)],'ppa':w['PPA allocation']['B15'].value,'refi':[w['New debt tranches'].cell(18,c).value for c in range(3,8)]}}
for c in range(1,5):
 root=p if c==1 else pathlib.Path('/tmp/ma_case'+str(c))
 _,rows=verify(root,c-1)
 for id,case,ev,dcf,eps1,eps5,lev,end in rows:out[id]['scenarios'].append(dict(case=case,ev=ev,dcf=dcf,eps1=eps1,eps5=eps5,peak=lev,end=end))
(p/'integrated_results.json').write_text(json.dumps(out,indent=2))
with (p/'integrated_scenario_results.csv').open('w') as f:
 wr=csv.writer(f);wr.writerow(['project','case','offer_ev_buyer_m','dcf_ev_buyer_m','eps_change_y1','eps_change_y5','peak_leverage','year5_leverage'])
 for id,x in out.items():
  for s in x['scenarios']:wr.writerow([id,*s.values()])
for id,x in out.items():
 a=x['thresholds'];b=x['decision'];desc=d[id];u='CHF' if id=='glacier' else 'USD'
 recommendation={'atlas':'Do not conclude the higher bid was justified. United Rentals’ walk-away was rational under this model, but its own financing, synergy and alternative investment returns require a separate contemporaneous analysis. Monitor actual net debt and integration progress.',
 'circuit':'Defer a full acquisition. Consider procurement cooperation or a smaller bolt-on while validating stand-alone cash conversion and Rexel’s own acquisition commitments.',
 'glacier':'Do not pursue a full merger at the modeled financing mix. Evaluate smaller targeted deals and regulatory remedies before reopening the case.'}[id]
 f=lambda v:f'{v:,.0f}'
 pct=lambda v:f'{100*v:.1f}%'
 txt=f"""
# Integrated model update (v0.4)

The following replaces the numerical conclusions of the preliminary static screen above. The earlier text is retained as a record of how the screen evolved. All values are in {u} million unless otherwise specified. The model uses {desc['base_year']} accounting data, rather than a December 2026 market valuation. The Atlas base case is a reconstructed scenario based on FY2024 accounting data, including H&E’s February 21 10-K filed two days after signing. It is not a public-information-only bid-date model or actual closing capital structure.

| Measure | Base case |
|---|---:|
| Offer EV | {f(a['Offer EV'])} |
| Standalone target DCF EV | {f(a['Target DCF EV'])} |
| Sponsor maximum EV at 20% assumed IRR | {f(b['Sponsor ability to pay EV'])} |
| PV of synergies net of tax and maintenance capex | {f(a['PV synergy value net of tax and capex'])} |
| Economic surplus / (shortfall) | {f(a['Economic surplus / (shortfall)'])} |
| Maximum economic offer EV | {f(a['Maximum economic offer EV'])} |
| Minimum annual run-rate EBITDA synergy | {f(a['Minimum steady-state EBITDA synergies'])} |
| Conservative pre-sweep debt funding ceiling | {pct(a['Maximum debt share (before sweep)'])} |
| Year 1 EPS change | {pct(b['Year 1 EPS change'])} |
| Year 5 EPS change | {pct(b['Year 5 EPS change'])} |
| Year 5 incremental ROIC proxy | {pct(b['Year 5 deal ROIC'])} |
| Assumed WACC | {pct(desc['wacc'])} |

### Decision
{recommendation}

### Four-scenario comparison
| Scenario | Offer EV | DCF EV | Peak forecast leverage | Year 5 EPS change |
|---|---:|---:|---:|---:|
"""
 for j,q in enumerate(x['scenarios']):
  txt+=f"| {['Base','Upside','Downside','Severe'][j]} | {f(q['ev'])} | {f(q['dcf'])} | {q['peak']:.2f}x | {pct(q['eps5']) if isinstance(q['eps5'],(float,int)) else 'N/M'} |\n"
 txt+="""
### Limitations and review gates
The balance sheets balance and modeled cash rolls forward, but arithmetic integrity does not establish predictive accuracy. Adjusted profit proxies differ by issuer. The year-one borrowing ceiling uses forecast year-one EBITDA and closing net debt before cash sweep, not a contractual covenant. Deal ROIC is simplified unlevered target NOPAT plus realized synergies less amortization over enterprise purchase price plus costs. It omits subsequent invested capital. The DCF uses independent WACC assumptions rather than a complete market-derived WACC build. Revenue is projected by business line with independent volume and price drivers. Historical fiscal-year-end vendor ratios and illustrative regulatory remedy economics and credit proxies are provided in supplemental tabs. Complete five-year line items, normalized share-price-based comps, full contractual maturity schedules, actual market share evidence and a full purchase accounting appraisal remain open. All dates, source documents and assumptions are in the workbook and source register.
"""
 path=p/id/'memo.md';old=path.read_text().split('# Integrated model update')[0].replace('GCG acquisition complicates a like-for-like comparison.','Future GCG financing could complicate the capital structure; the September 25 announcement anticipated a year-end 2026 closing.').replace('rounded reported data','reported data')
 extra=x['v4']
 txt += '\n### Valuation, credit and remedy exhibits (v0.4)\n\n'
 txt += '| Valuation method | Low EV | High EV |\n|---|---:|---:|\n'
 for name,lo,hi in extra['football']:
  txt += f'| {name} | {f(lo) if lo is not None else "N/A"} | {f(hi) if hi is not None else "N/A"} |\n'
 txt += f'\nIllustrative economic surplus under low, moderate and severe remedy assumptions: {", ".join(f(q) for q in extra["remedy"])} {u}m. These are assumptions, not observed market shares or legal risk estimates. The incremental goodwill residual is {f(extra["ppa"])} {u}m; not actual PPA. Standalone new-debt tranche refinancing gaps by year are {", ".join(f(q) for q in extra["refi"])} {u}m before existing maturities.\n'
 path.write_text(old+'\n'+txt)
 questions=[
 ('What business decision does this case answer?',recommendation),
 ('What is enterprise value versus equity value?',f"EV is the value of operating assets including lender claims. The base offer EV is {f(a['Offer EV'])} {u}m. Subtract target net financial debt to derive equity consideration, then add integration and fees to sources and uses."),
 ('How did you calculate unlevered free cash flow?', 'EBIT less cash taxes on operating profit, plus depreciation, less net asset investment and the change in operating working capital. The integrated forecast links cash flow to asset and debt schedules.'),
 ('How did you value the target?',f"Discount five annual unlevered cash flows plus terminal value. At assumed WACC {pct(desc['wacc'])} and growth {pct(desc['terminal_growth'])}, DCF EV is {f(a['Target DCF EV'])} {u}m."),
 ('How does the LBO backsolve for price?',f"Start with 4x entry debt and a 20% required IRR. Use after-tax interest and operating free cash flow to repay debt. Discount terminal sponsor proceeds at the hurdle and add entry debt, then account for fees. The indicative ceiling is {f(b['Sponsor ability to pay EV'])} {u}m."),
 ('How much synergy would justify the offer?',f"The value model requires {f(a['Minimum steady-state EBITDA synergies'])} {u}m annual EBITDA after a three-year ramp, with tax and reinvestment effects. It assumes perpetual synergies, so treat this as a conditional hurdle."),
 ('How does your financing model work?',f"Sources equal purchase equity consideration, integration and transaction fees. New debt funds an assumed {pct(desc['debt_pct'])} of uses, with equity covering the balance. The model reprices opening debt at an assumed blended rate, a limitation."),
 ('Why can EPS accretion be misleading?',f"EPS changes {pct(b['Year 1 EPS change'])} in year one and {pct(b['Year 5 EPS change'])} in year five. Share issuance and interest affect EPS, whereas value creation depends on cash flows, price and cost of capital."),
 ('How did you check Excel for errors?', 'Use linked formulas, compare sources and uses, check assets less liabilities less equity, verify cash roll-forward, then reproduce the statements and scenarios independently in Python and compare cached cell values. Inspect a discrepancy back to source, currency and period.'),
 ('What would change your recommendation?',f"Reassess price against the {f(a['Maximum economic offer EV'])} {u}m modeled ceiling, negotiate funding and test realizable synergies. Obtain dated trading comps, segment forecasts, debt instruments and regulatory analysis before making a binding decision.")
 ]
 guide=f"# {id.title()} interview study guide\n\n**Practice with the actual workbook and explain the assumptions in your own words.**\n\n## Thirty-second explanation\nI analyzed {desc['buyer']} and {desc['target']} using their reported financial information and an independent five-year merger model. I compared a proposed enterprise value of {f(a['Offer EV'])} {u}m with standalone cash flow value, sponsor ability to pay, financing capacity and synergy requirements. My conclusion is conditional: {recommendation}\n\n## Two-minute explanation\nStart with the transaction status: {desc['status']}. Explain how revenue, working capital, asset investment and interest flow into the income statement, balance sheet and cash flow statement. The target DCF is {f(a['Target DCF EV'])} {u}m, versus the {f(a['Offer EV'])} {u}m offer. In the integrated model the base economic surplus is {f(a['Economic surplus / (shortfall)'])} {u}m. Year-five EPS and ROIC need separate interpretation: EPS changes {pct(b['Year 5 EPS change'])}, while deal ROIC is {pct(b['Year 5 deal ROIC'])} against {pct(desc['wacc'])} WACC. The severe case raises peak leverage to {x['scenarios'][3]['peak']:.2f}x. Finish by describing how Python independently validates Excel and what further evidence is needed.\n\n## Ten technical questions\n"
 for j,(q,ans) in enumerate(questions,1):guide+=f"\n### {j}. {q}\n{ans}\n"
 (p/id/'interview_guide.md').write_text(guide)
