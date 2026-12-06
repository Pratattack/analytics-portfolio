-- Values are GBP millions unless otherwise specified. Overlapping PSR periods are NOT additive.
SELECT season, CAST(owner_tagged AS REAL)/CAST(reported_sponsor AS REAL) AS owner_share FROM reconstruction;
SELECT SUM(CAST(owner_tagged AS REAL)) AS historical_tagged, SUM(CAST(profit_overstatement AS REAL)) AS net_profit_adjustments FROM reconstruction;
SELECT season, CAST(restated_loss AS REAL)-CAST(limit_gbp_m AS REAL) AS calculated_breach, breach, fmv_breach FROM psr;
SELECT scenario, MAX(CAST(funding_gap_proxy AS REAL)) AS peak_end_year_gap FROM stress GROUP BY scenario;
