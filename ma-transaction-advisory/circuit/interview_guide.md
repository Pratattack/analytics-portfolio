# Circuit interview study guide

**Practice with the actual workbook and explain the assumptions in your own words.**

## Thirty-second explanation
I analyzed WESCO and Rexel using their reported financial information and an independent five-year merger model. I compared a proposed enterprise value of 14,220 USDm with standalone cash flow value, sponsor ability to pay, financing capacity and synergy requirements. My conclusion is conditional: Defer a full acquisition. Consider procurement cooperation or a smaller bolt-on while validating stand-alone cash conversion and Rexel’s own acquisition commitments.

## Two-minute explanation
Start with the transaction status: Hypothetical; no announced deal assumed. Explain how revenue, working capital, asset investment and interest flow into the income statement, balance sheet and cash flow statement. The target DCF is 12,495 USDm, versus the 14,220 USDm offer. In the integrated model the base economic surplus is -325 USDm. Year-five EPS and ROIC need separate interpretation: EPS changes 8.0%, while deal ROIC is 8.0% against 9.0% WACC. The severe case raises peak leverage to 7.81x. Finish by describing how Python independently validates Excel and what further evidence is needed.

## Ten technical questions

### 1. What business decision does this case answer?
Defer a full acquisition. Consider procurement cooperation or a smaller bolt-on while validating stand-alone cash conversion and Rexel’s own acquisition commitments.

### 2. What is enterprise value versus equity value?
EV is the value of operating assets including lender claims. The base offer EV is 14,220 USDm. Subtract target net financial debt to derive equity consideration, then add integration and fees to sources and uses.

### 3. How did you calculate unlevered free cash flow?
EBIT less cash taxes on operating profit, plus depreciation, less net asset investment and the change in operating working capital. The integrated forecast links cash flow to asset and debt schedules.

### 4. How did you value the target?
Discount five annual unlevered cash flows plus terminal value. At assumed WACC 9.0% and growth 2.5%, DCF EV is 12,495 USDm.

### 5. How does the LBO backsolve for price?
Start with 4x entry debt and a 20% required IRR. Use after-tax interest and operating free cash flow to repay debt. Discount terminal sponsor proceeds at the hurdle and add entry debt, then account for fees. The indicative ceiling is 11,815 USDm.

### 6. How much synergy would justify the offer?
The value model requires 349 USDm annual EBITDA after a three-year ramp, with tax and reinvestment effects. It assumes perpetual synergies, so treat this as a conditional hurdle.

### 7. How does your financing model work?
Sources equal purchase equity consideration, integration and transaction fees. New debt funds an assumed 50.0% of uses, with equity covering the balance. The model reprices opening debt at an assumed blended rate, a limitation.

### 8. Why can EPS accretion be misleading?
EPS changes -6.1% in year one and 8.0% in year five. Share issuance and interest affect EPS, whereas value creation depends on cash flows, price and cost of capital.

### 9. How did you check Excel for errors?
Use linked formulas, compare sources and uses, check assets less liabilities less equity, verify cash roll-forward, then reproduce the statements and scenarios independently in Python and compare cached cell values. Inspect a discrepancy back to source, currency and period.

### 10. What would change your recommendation?
Reassess price against the 13,898 USDm modeled ceiling, negotiate funding and test realizable synergies. Obtain dated trading comps, segment forecasts, debt instruments and regulatory analysis before making a binding decision.
