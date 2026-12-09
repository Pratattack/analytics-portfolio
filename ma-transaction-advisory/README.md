# M&A and Transaction Advisory | research release v0.4

Independent portfolio research for Prathamesh Singh. **Independent research release, not commissioned investment banking work or investment advice.** Technical tests passed; diligence gaps remain. Research cut-off 9 December 2026. Atlas is a completed-deal retrospective using FY2024 anchors and contemporaneous bid evidence; H&E FY2024 10-K was filed 21 February, two days after signing. The model is a reconstructed analysis, not a strictly public-information-only bid-date model. Subsequent 2025–26 outcomes are separate. Circuit and Glacier are hypothetical, anchored to FY2025 accounts with selected 2026 developments. Historical FY2025 end vendor ratios are not current prices; Atlas retains original adviser evidence.

## Review the deliverables

- Each case directory contains an editable Excel model (30 sheets Atlas; 28 each Circuit and Glacier), an updated memorandum and ten-question interview guide. Files retain the original screening filename for reproducibility.
- Each also contains a 18-slide board presentation draft, composed with editable text and tables.
- Open `integrated_dashboard.html` locally for a self-contained transaction simulator. Change the price, debt/equity mix, synergy, rate, WACC, terminal growth or scenario. The older dashboard.html is retained as a v0.1 screening reference only.
- `deals.json`, `financial_spreads.json`, `source_register.csv` and `historical_extracts.csv` document data provenance. `integrated_results.json` and `integrated_scenario_results.csv` contain computed results and exhibits. `audit.txt` covers original screening checks; `integrated_audit.txt` covers newer model tests.
- `build.mjs`, `extend.mjs` and `extension_v4.mjs` generate the Excel models using @oai/artifact-tool where installed. Run `node build.mjs /absolute/path/to/ma_review` with scenario environment MA_CASE=1 (default) through 4. Preserve the base output. For extra scenarios, copy deals.json, financial_spreads.json and five_year_extracts.json to a separate working directory and pass that location.
- `python verify_integrated.py /path/to/case-output 1` independently recalculates operating, valuation, debt and EPS formulas and compares cached Excel results (openpyxl required). Change number 1–4 to match the case selector. `python validate.py` checks the original screening sheets, disclosure-based PPA and SQL data keys. `validation.sql` is the reusable original SQL validation.
- `integrated_dashboard.js` is an independent JavaScript calculation implementation, embedded by `python build_dashboard.py`. `make_review.py` refreshes reports and model-linked deck data after scenario directories have been created in /tmp/ma_case2–4. `build_decks.mjs` creates the presentations in the same runtime; it relies on bundled presentation utilities. Source filings are linked rather than redistributed. enrich_history.py builds the additional five-year extracts; verify_dashboard.py checks the dashboard outputs for all scenario builds.

## Model navigation

Start at Decision review, then Value and thresholds. Control contains the primary transaction assumptions. Forecast inputs B14 selects 1 Base, 2 Upside, 3 Downside or 4 Severe. Financial actuals is the two-year condensed statement extract, Historical retains selected five-year historical indicators. Buyer 5Y extracts and Target 5Y extracts provide 527 source-dated observations in total, including five years of revenue and cash flow from operations for every company. Buyer operating and Target operating link the standalone statements. Integrated valuation derives the cash-flow DCF, sensitivity grid and reverse growth. Sponsor LBO calculates hypothetical leverage and returns. Merger financing links new debt, cash/equity funding, PPA amortization, synergy ramp, leverage, EPS and ROIC. Market references records dated disclosed multiples. Atlas evidence and Atlas PPA retain transaction-specific evidence. Model checks separates mathematical integrity from the evidence readiness decision.

## Methodology, caveats and data dictionary

See DATA_DICTIONARY.md. All currency amounts are in millions unless noted. Original static scenario and DCF sheets are deliberately kept as a record; use integrated results for the new decision. No current market prices, external consensus, or official agency ratings are invented. Acquisition multiples, WACC, FX and issuance-price inputs are independent cases unless explicitly identified as historical disclosures. Forecast BS residuals are fixed, debt is carrying debt rather than legal principal, company earnings definitions mix GAAP, IFRS and adjusted metrics, and transaction credit limits are illustrative analytical constraints.

## Validation

The integrated model was rebuilt for all 12 combinations (three companies by four scenarios). Independent Excel/Python comparisons and JavaScript/Excel comparisons passed; source and use, standalone forecast BS/CF and merger cash reconciliations pass. Slide drafts were exported and rendered (54 slides). Testing does not establish market realism. Actual historical total liabilities/cash reconciliation remains incomplete for some issuer years. Five-year extract coverage is expanded; many line items are still blank. Complete five-year detailed statements, finance instruments and ratings, market-date valuation and current comparable groups, validated operating segment assumptions, full merger balance sheet/PPA, legal/regulatory studies, genuine independent line-by-line source audit, and deeper cross-device browser testing are still required. See RELEASE_QA.md for subsequent live desktop/mobile smoke tests. This is a public analytical research checkpoint, not a completed institutional diligence package.

## Repository and publication

Read-only inspection found existing portfolio and United Rentals fleet capital allocation study; this is a distinct H&E acquisition question. The owner explicitly authorized publication of this research release with the unresolved diligence gates disclosed. GATE_REVIEW.md preserves the pre-release gate assessment; it does not certify institutional diligence.


## v0.4 upgrade
- Segment revenue forecasts for all six issuers now link directly into the standalone operating models. Volume/mix and price assumptions are independent, with historical evidence. Some revenue categories are not operating segments.
- Trading comparables and valuation football field include historical FY2025 vendor ratios (not current market quotes) and Atlas adviser forecast multiples; three formula-driven native charts. Peer selection, lease differences and vendor implied denominators remain limiting.
- Separate preliminary PPA, reported principal maturity evidence, illustrative new debt tranches, FFO/debt and leverage credit ratios, and HHI/remedy scenario screens. Official ratings are only historical disclosed ratings; no synthesized agency rating.
- Source coverage reports each issuer-year observation count and historical balance sheet reconciliation where source totals are available. Remaining blanks are intentional. All cited IDs resolve in the source register; this is not a fresh source-by-source read of all 527 observations.
- Visual dashboard test remains blocked: local browser executable missing and connected browser disallows private data-URL preview. JavaScript outputs independently reconciled to Excel. No public upload performed.

Read GATE_REVIEW.md and source_link_checks.csv for the current publication decision. 71 register entries tested; 62 direct retrievals, nine direct-open failures (seven have indexed or alternate primary-source references). All 30 issuer-year historical totals reconcile within reporting rounding.
