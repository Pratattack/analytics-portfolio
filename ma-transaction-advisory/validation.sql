-- Import historical_extracts.csv into historical (columns as CSV header).
SELECT project, company, metric, year, COUNT(*) AS duplicates
FROM historical GROUP BY 1,2,3,4 HAVING COUNT(*) > 1;
SELECT project,company,metric,MIN(year) AS first_year,MAX(year) AS last_year,
 COUNT(DISTINCT year) AS periods FROM historical GROUP BY 1,2,3;
SELECT * FROM historical WHERE value IS NULL OR currency IS NULL OR source_id IS NULL;

-- Use the five_year_extracts.csv table with typed columns
-- project, role, company, year, metric, value_millions, currency, source.
-- Unique observations:
SELECT project, role, year, metric, COUNT(*) AS duplicates
FROM five_year_extracts GROUP BY project,role,year,metric HAVING COUNT(*)>1;
-- Historical coverage and availability, without filling missing cells:
SELECT project,role,metric,COUNT(DISTINCT year) AS available_years
FROM five_year_extracts GROUP BY project,role,metric;
