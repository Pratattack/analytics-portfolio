# Glacier interview study guide

**Practice with the actual workbook and explain the assumptions in your own words.**

## Thirty-second explanation
I analyzed Nestlé and Danone using their reported financial information and an independent five-year merger model. I compared a proposed enterprise value of 53,043 CHFm with standalone cash flow value, sponsor ability to pay, financing capacity and synergy requirements. My conclusion is conditional: Do not pursue a full merger at the modeled financing mix. Evaluate smaller targeted deals and regulatory remedies before reopening the case.

## Two-minute explanation
Start with the transaction status: Hypothetical; no announced deal assumed. Explain how revenue, working capital, asset investment and interest flow into the income statement, balance sheet and cash flow statement. The target DCF is 50,299 CHFm, versus the 53,043 CHFm offer. In the integrated model the base economic surplus is 2,594 CHFm. Year-five EPS and ROIC need separate interpretation: EPS changes -1.8%, while deal ROIC is 5.4% against 7.5% WACC. The severe case raises peak leverage to 6.36x. Finish by describing how Python independently validates Excel and what further evidence is needed.

## Ten technical questions

### 1. What business decision does this case answer?
Do not pursue a full merger at the modeled financing mix. Evaluate smaller targeted deals and regulatory remedies before reopening the case.

### 2. What is enterprise value versus equity value?
EV is the value of operating assets including lender claims. The base offer EV is 53,043 CHFm. Subtract target net financial debt to derive equity consideration, then add integration and fees to sources and uses.

### 3. How did you calculate unlevered free cash flow?
EBIT less cash taxes on operating profit, plus depreciation, less net asset investment and the change in operating working capital. The integrated forecast links cash flow to asset and debt schedules.

### 4. How did you value the target?
Discount five annual unlevered cash flows plus terminal value. At assumed WACC 7.5% and growth 2.5%, DCF EV is 50,299 CHFm.

### 5. How does the LBO backsolve for price?
Start with 4x entry debt and a 20% required IRR. Use after-tax interest and operating free cash flow to repay debt. Discount terminal sponsor proceeds at the hurdle and add entry debt, then account for fees. The indicative ceiling is 40,827 CHFm.

### 6. How much synergy would justify the offer?
The value model requires 579 CHFm annual EBITDA after a three-year ramp, with tax and reinvestment effects. It assumes perpetual synergies, so treat this as a conditional hurdle.

### 7. How does your financing model work?
Sources equal purchase equity consideration, integration and transaction fees. New debt funds an assumed 40.0% of uses, with equity covering the balance. The model reprices opening debt at an assumed blended rate, a limitation.

### 8. Why can EPS accretion be misleading?
EPS changes -9.5% in year one and -1.8% in year five. Share issuance and interest affect EPS, whereas value creation depends on cash flows, price and cost of capital.

### 9. How did you check Excel for errors?
Use linked formulas, compare sources and uses, check assets less liabilities less equity, verify cash roll-forward, then reproduce the statements and scenarios independently in Python and compare cached cell values. Inspect a discrepancy back to source, currency and period.

### 10. What would change your recommendation?
Reassess price against the 55,611 CHFm modeled ceiling, negotiate funding and test realizable synergies. Obtain dated trading comps, segment forecasts, debt instruments and regulatory analysis before making a binding decision.
