-- career_totals
SELECT player, SUM(apps) AS apps, SUM(goals) AS goals, SUM(assists) AS assists,
       ROUND(1.0*SUM(goals)/SUM(apps),3) AS goals_per_game
FROM splits GROUP BY player;

-- best_teams
SELECT player, team, ROUND(1.0*(goals+assists)/apps,2) AS ga_per_game,
       RANK() OVER (PARTITION BY player ORDER BY 1.0*(goals+assists)/apps DESC) AS rank_for_player
FROM splits;

-- goals_by_age
WITH long AS (
  SELECT 'Messi' AS player, year, year-1987 AS age, messi AS goals FROM yearly
  UNION ALL
  SELECT 'Ronaldo', year, year-1985, ronaldo FROM yearly)
SELECT player, year, age, goals,
       SUM(goals) OVER (PARTITION BY player ORDER BY year) AS cumulative_goals
FROM long ORDER BY player, year;
