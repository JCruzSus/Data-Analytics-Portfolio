# Source Inventory and Collection Plan

Last reviewed: 2026-12-30

## Purpose

This document records candidate sources for the Messi vs. Ronaldo comparison before statistics are entered into the project dataset. A source is not treated as complete merely because it displays a career total.

## Candidate source assessment

| Source | Potential use | Coverage and limitations | Project decision |
|---|---|---|---|
| FBref player comparison and player-season tables | Standardized domestic-league appearances, starts, minutes, goals, assists, penalty goals, and per-90 measures | The comparison page exposes domestic-league scope and useful standardized fields. FBref's current comparison output warns that totals may not be complete for all senior-level play. Coverage can vary by competition, season, and statistic. | Use as a candidate source for a clearly labeled domestic-league dataset only after checking season rows and coverage notes. Do not label it full-career/all-competition data. |
| StatsBomb Open Data | Match-level event analysis for selected competitions and seasons | Open data covers selected competitions/seasons, not every match in either player's career. It cannot independently support a complete career comparison. | Optional extension for a small, explicitly scoped match-level case study; not the backbone of career totals. |
| Official competition, club, and national-team sources | Verification of selected records, international appearances, goals, trophies, and awards | Sources are fragmented across organizations and may use different definitions and reporting periods. | Use for targeted verification and achievements context; record the exact source for each field. |

## FBref fields to evaluate

The comparison output includes the following domestic-league fields where available:

- Matches played (MP), starts, minutes, and 90-minute equivalents
- Goals, assists, and goal contributions
- Non-penalty goals (G-PK), penalties, and penalty attempts
- Per-90 rates for goals, assists, goal contributions, and non-penalty goals

Do not assume every field has identical historical coverage. Preserve missing values and document any coverage note shown for a season or statistic.

## Data collection rules

1. Keep domestic league, other club competitions, and international matches in separate scopes.
2. Do not combine league-only rows with all-competition totals.
3. Store one row per player, season, and competition scope; avoid mixing competition totals into season totals without a documented aggregation rule.
4. Retain source name, source URL, retrieval date, and source notes with collected records.
5. Preserve unavailable values as null/blank, not zero.
6. Calculate per-90 rates from minutes and event totals when the source provides the necessary inputs; document the formula and rounding.
7. Validate season coverage, duplicate player-season-scope keys, and arithmetic consistency before analysis.
8. Do not publish a career total unless its competition scope and season coverage are explicit.
9. Treat the peak-season index as a project-defined comparison tool, not an objective ranking of player quality.

## Current collection status

No player statistics have been entered into the project dataset yet. This is intentional: source scope and coverage must be verified before data is transcribed or transformed.

## References

- FBref Player Comparison Finder: https://fbref.com/stathead/player_comparison.cgi?amp=&request=1
- FBref Stathead player comparison: https://fbref.com/en/stathead/player_comparison.cgi
- StatsBomb Open Data repository: https://github.com/statsbomb/open-data

