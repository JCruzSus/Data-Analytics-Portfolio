# Data dictionary

## player_season_stats.csv

One row per player, season, club, and competition. Do not aggregate across incompatible competition scopes without stating the scope.

| Field | Type | Definition |
|---|---|---|
| player | text | Lionel Messi or Cristiano Ronaldo |
| season | text | Season label, e.g. 2011-12 |
| club | text | Club represented |
| competition | text | Named competition |
| competition_scope | category | domestic_league, domestic_cup, continental, other_club |
| appearances | integer | Matches played, as defined by source |
| starts | integer | Matches started |
| minutes | integer | Minutes played |
| goals | integer | Goals scored |
| assists | numeric | Assists, preserving source definition |
| penalty_goals | integer | Penalty goals, if available |
| source | text | Publisher/database name |
| source_url | text | Direct source URL |
| accessed_date | date | Date the source was accessed |
| notes | text | Definitions, caveats, or coverage notes |

## international_stats.csv

One row per player, year/season, national team, and competition. Keep this separate from club records.

## achievements.csv

One row per player, achievement, and organization/year. Team trophies and individual awards must be distinguished.

## Derived measures

- goals_per_90 = goals / minutes * 90
- assists_per_90 = assists / minutes * 90
- goal_contributions_per_90 = (goals + assists) / minutes * 90
- minutes_per_goal = minutes / goals

Return null when the denominator or required source field is missing or zero. Do not treat unavailable values as zero. Calculate rates from summed numerators and denominators when aggregating multiple rows; do not average already-rounded per-90 values.
