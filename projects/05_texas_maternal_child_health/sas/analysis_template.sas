/* Illustrative SAS starter; not executed in this project. */
PROC IMPORT DATAFILE="data/raw/dshs_maternal_child_health_published_aggregates.csv"
 OUT=work.health_indicators DBMS=CSV REPLACE;
 GETNAMES=YES;
 GUESSINGROWS=MAX;
RUN;
PROC CONTENTS DATA=work.health_indicators; RUN;
PROC MEANS DATA=work.health_indicators N MEAN STD MIN MAX MAXDEC=2;
 CLASS indicator_code population_group;
 VAR value;
RUN;
PROC FREQ DATA=work.health_indicators;
 TABLES year*provisional_flag / NOCOL NOROW NOPERCENT;
RUN;
