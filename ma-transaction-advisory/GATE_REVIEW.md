# Private review v0.4 | publication gate assessment

Research cutoff 9 December 2026. This package is not cleared for publication.

| Gate | Result | Specific remaining requirement |
|---|---|---|
| Historical statements and segments | Improved, incomplete | 527 dated observations; all 30 historical balance-sheet totals reconcile within disclosed statement rounding. Each issuer has five years of revenue and operating cash flow, and forecast revenue is built by segment or product category. Older detailed IS/BS/CF line items and separately modeled segment margins are not complete. |
| Valuation comps and football field | Improved, incomplete | Three native formula-linked range charts; dated FY2025 vendor multiples and Atlas contemporaneous 2025E estimates. Independent share-price, diluted shares, EV and lease-adjusted EBITDA reconstruction remains incomplete, particularly for high-margin peers and precedents. |
| PPA, debt, credit | Improved, incomplete | Reconciled incremental PPA proxy, disclosed contractual maturities for Herc combined (post-close), WESCO, Rexel and Danone; tranche model and historical rating context. Nestlé complete maturity schedule, borrower-specific coupons, covenant details, and true merger opening balance sheet/DTL rollforward outstanding. No estimated rating presented as official. |
| Regulatory | Improved, incomplete | Three hypothetical concentration and remedy stresses including divestiture proceeds, foregone value, synergy haircut and delay. Actual local-market share data and regulator-specific legal analysis remain unverified. |
| Responsive simulator | Arithmetic pass; visual gate failed | 312 JavaScript/Excel comparisons, but local browser binary unavailable and connected browser rejected data-URL preview. The standalone HTML is not publicly hosted, so no genuine desktop/mobile browser rendering has been completed. |
| Source verification | Partial | All historical source IDs resolve in the register; 71 source entries subjected to link retrieval attempts (62 retrieved, nine direct-open failures). Most failed links could be found via indexed pages or alternate primary-source links (see supplemental evidence); individual numeric cells still need independent source auditing. |

## Independent tests
- 4,680 Excel/Python core model checks across all 12 scenario builds.
- 716 supplementary Excel/Python checks (segments, market ratios, PPA, debt tranches, credit proxies, regulation).
- 312 JavaScript/Excel comparison checks.
- 5,708 total comparisons; all passed. No cached formula errors in the modeled scenarios.
- 86 workbook sheets and 3,060 formulas in the saved base files (check integrated_audit.txt for exact current count). Three editable stacked-bar range charts verified in workbook archives.
- 54 board slides exported and rendered. New slide contact sheet reviewed; no gross overlap or clipping at preview size.
- Historical BS checks: 30/30 issuer-years; whole-million Danone 2022 rounding discrepancy of 1m, Rexel two 0.1m differences. These are retained, not plugged.
- No GitHub push or site deployment.

## Supplemental source retrieval
The direct-open tool did not retrieve several known source URLs. The following indexed primary-source corroboration was located during this pass, not a substitute for a cell-by-cell review:
- A11: https://www.sec.gov/Archives/edgar/data/1364479/000136447925000021/hriannualreport.pdf#page=38
- C5 alternate issuer PDF: https://www.rexel.com/app/uploads/2026/03/Rexel-URD-2025.12-EN-BD.pdf#page=3
- C8 alternate SEC exhibit: https://www.sec.gov/Archives/edgar/data/52795/000114036120000665/nc10007564x2_ex99-2.htm
- G5 official indexed release: https://www.danone.com/newsroom/press-releases/full-year-results-2024.html
- G6 issuer release PDF: https://www.danone.com/content/dam/corp/global/danonecom/investors/en-all-publications/2026/pressreleases/danonepr200226.pdf#page=1
- G7 indexed page: https://www.danone.com/content/dam/corp/global/danonecom/investors/en-all-publications/2026/registrationdocuments/danoneurdaccessible.pdf#page=69
- G11 issuer release PDF: https://www.nestle.com/sites/default/files/2024-02/2023-full-year-results-press-release-en.pdf#page=13
- C1 and G19 direct retrieval still unresolved. Recheck against issuer annual report archives before release.

Do not present this as final, institution-certified or approved for publication. The analyst scenarios do not constitute investment advice.
