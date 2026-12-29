-- Statewide 2012 vs 2021 change
SELECT indicator_code,indicator_name,
 MAX(CASE WHEN year=2012 AND population_group='Texas' THEN value END) AS value_2012,
 MAX(CASE WHEN year=2021 AND population_group='Texas' THEN value END) AS value_2021,
 ROUND(MAX(CASE WHEN year=2021 AND population_group='Texas' THEN value END)-
 MAX(CASE WHEN year=2012 AND population_group='Texas' THEN value END),2) AS absolute_change
FROM health_indicators GROUP BY indicator_code,indicator_name ORDER BY indicator_name;

-- 2021 group comparison
SELECT indicator_name,population_group,value,unit,provisional_flag
FROM health_indicators WHERE year=2021 ORDER BY indicator_name,value DESC;

-- Year-over-year statewide change with LAG
WITH s AS (
 SELECT indicator_code,indicator_name,year,value,unit,
 LAG(value) OVER(PARTITION BY indicator_code ORDER BY year) AS prior_value
 FROM health_indicators WHERE population_group='Texas'
)
SELECT indicator_name,year,value,prior_value,ROUND(value-prior_value,2) AS yoy_change,unit
FROM s ORDER BY indicator_name,year;

-- Duplicate business keys (expected: zero rows)
SELECT year,indicator_code,population_group,COUNT(*) AS n
FROM health_indicators GROUP BY year,indicator_code,population_group HAVING COUNT(*)>1;

-- Null and range checks (expected: zero rows)
SELECT * FROM health_indicators
WHERE value IS NULL OR value<0 OR (unit LIKE 'percent%' AND value>100);
