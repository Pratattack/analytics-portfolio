# Data dictionary and methodology

| Field | Definition / basis |
|---|---|
| buyer_sales, target_sales | Reported FY baseline revenue, local-currency millions |
| buyer_ebitda, target_ebitda | Disclosed adjusted or derived EBITDA, definition differs among companies |
| buyer_debt, target_debt | Issuer net financial debt proxy in local currency, not gross carrying debt |
| Gross carrying debt | Balance-sheet interest-bearing debt as extracted; can differ from issuer net-debt basis |
| Cash, Receivables, Inventory, Trade payables | Reported or grouped balance-sheet accounts; missing data left blank in actuals |
| FX | Buyer currency per unit of target currency; illustrative for hypothetical transactions |
| price_multiple | Assumed offer EV / baseline translated target EBITDA, except Atlas announcement reference |
| debt_pct | New debt funding fraction of modeled acquisition uses |
| synergy | Steady-state annual EBITDA benefit, buyer currency millions; 1/3, 2/3 and full ramp |
| integration | Initial cash implementation cost; assumed and separately disclosed from actual Atlas PPA |
| growth and margin | Independently specified target growth and adjusted profit margin; case-specific scenario overlays |
| capex, da | Percentage of revenue; capex net of disposal proceeds where available, D&A simplified |
| WC | Revenue-scaled receivables plus inventory less payables; missing Herc inventory included in fixed asset residual |
| Cash taxes | Positive pretax profit multiplied by assumed tax rate; no modeled loss carry-forward |
| Cash flow from operations proxy | Net income plus depreciation less change in operating WC |
| UFCF | EBIT less cash tax on EBIT plus D&A less net asset investment and change in WC |
| Debt sweep | Uses surplus cash after dividends and net asset investment; deficits imply new debt draws |
| DCF EV | End-of-year 5-year UFCF and perpetual terminal value; assumed WACC and terminal growth |
| Sponsor EV | Entry leverage plus terminal sponsor proceeds discounted at a 20% hurdle, adjusted for fees |
| Sources and uses | Target equity price, initial integration and fee costs funded by debt, new equity and optional cash |
| PPA amortization | Illustrative 20% equity price intangible step-up over 10 years; not actual appraised assets |
| EPS change | Combined modeled profit / expanded share count divided by standalone proxy EPS, minus 1; N/M when standalone EPS nonpositive |
| Leverage | Combined net carrying debt divided by modeled EBITDA; policy ceiling, not covenant |
| Deal ROIC proxy | Target EBIT + realized synergy less PPA amortization, after tax / initial EV plus integration and fees |
| Economic surplus | DCF EV + perpetuity of phased synergies net of tax and maintenance capex – EV – integration – fees |
| Maximum economic offer EV | Algebraic zero-surplus price allowing fees proportional to EV |
| Maximum year-one debt share | Conservative pre-sweep leverage constraint using year-one EBITDA, excludes rate/equity feedback |
| Evidence readiness | WITHHELD until material outstanding research and verification are complete |

Dates and source URLs are in source_register.csv. Source IDs map to deals.json and each Sources worksheet. The latest model is FY2024/FY2025 anchored, not a current market price valuation.


## v0.4 inputs
`deals.json` segments: sales reported local millions, price and volume additive independent rates, evidence source ID. `valuation_peers` contains FY2025 year-end EV/EBITDA ratios supplied by a secondary financial data provider, not normalized or current. `debt_disclosures` preserve issuer, period, nominal amount, currency and basis. `rating_evidence` explicitly dates issuer/security ratings. Regulatory shares are percentage points, hypothetical only; divestiture and synergy fractions are unit fractions. `source_coverage.csv` is a coverage report, not evidence of full historical financial statement completion.
