DROP TABLE IF EXISTS health_indicators;
CREATE TABLE health_indicators (
 year INTEGER NOT NULL CHECK(year BETWEEN 2012 AND 2021),
 indicator_code TEXT NOT NULL,
 indicator_name TEXT NOT NULL,
 population_group TEXT NOT NULL,
 value REAL NOT NULL CHECK(value >= 0),
 unit TEXT NOT NULL,
 source_table TEXT NOT NULL,
 provisional_flag INTEGER NOT NULL CHECK(provisional_flag IN (0,1)),
 PRIMARY KEY(year,indicator_code,population_group)
);
CREATE INDEX idx_indicator_year ON health_indicators(indicator_code,year);
