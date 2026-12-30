# Source Inventory and Collection Plan

Last reviewed: 2026-12-30

## Purpose

This document records candidate sources for the Messi vs. Ronaldo comparison before statistics are entered into the project dataset. A source is not treated as complete merely because it displays a career total. Candidates are classified by the part of the analysis they can support.

## Best candidate sources

| Source | Available data / coverage | Strengths | Limitations and risks | Project decision |
|---|---|---|---|---|
| **FBref / Stathead** — https://fbref.com/ | Player-season standard, playing-time, shooting, passing, possession and other tables. Stathead results show Messi and Ronaldo domestic-league season coverage, with playing time, goals, assists, penalties and per-90 fields. | Established structured football statistics; consistent table definitions; player IDs; season and competition filters. | Coverage is not every senior competition. FBref explicitly warns that totals may be incomplete for all senior-level play. Some Stathead result detail requires subscription. | **Primary candidate** for comparable domestic-league season data, with scope and gaps explicitly recorded. |
| **11footy dataset** — https://github.com/fm-devlab/11footy-dataset | Match, event, shot, lineup and statistics data. Covers the five major European leagues and second divisions, UEFA club competitions, and national-team football; includes CSV and SQLite releases. | Relational structure, stable IDs, documented NULL handling, release checksums, and documented event-layer conventions. Potentially useful for match-level season aggregates across club and national teams. | License is CC BY-NC 4.0 (non-commercial); source coverage and player-stat completeness must be checked by competition and season. Not a ready-made Messi/Ronaldo season summary. | **High-priority candidate**. Inspect player/match coverage for both players before relying on it; preserve attribution and license restrictions. |
| **Understat aggregated player statistics** — https://github.com/vibedatascience/understat_players_aggregated | Six leagues (EPL, La Liga, Bundesliga, Serie A, Ligue 1, RFPL), 2014/15–2024/25 complete seasons; ~37,000 player-season-club records. Goals, assists, minutes, xG, xA, shots, key passes and more. | Player IDs; advanced metrics; documented split club records for mid-season transfers; reproducible CSV/Parquet downloads. | Starts in 2014/15, so misses earlier peak years. League-only scope; not a complete all-competition career dataset. Aggregated repository is a third-party compilation sourced from Understat and needs validation against the source. | **High-priority supplemental source** for recent league seasons and xG analysis, not historical career totals. |
| **StatsBomb Open Data** — https://github.com/statsbomb/open-data | Selected competitions and matches, including Messi Barcelona La Liga matches used in a public season-by-season project (2004/05–2020/21). | Detailed event-level data: shots, locations, passes, carries, chances and xG-related analysis; source data and schemas are publicly accessible. | Selected match coverage only, not every match or every season for both players. A published Messi analysis notes one missing 2007/08 match and an undercount relative to the official goal total. | **High-priority analytical extension** for selected-match tactical/shot analysis. Never use as a complete career total. |
| **Messi and Ronaldo goal-by-goal Kaggle-derived files** — https://github.com/INFO-526-S24/project-final-GraphicalGeniuses | Repository README describes paired messi.csv and ronaldo.csv goal logs with 698 and 701 rows respectively, through 2022; fields include season, competition, result, opponent and goal details. | Useful goal-level rows for competition, opponent, minute and goal-type analyses; both players represented in a common project. | Goal-log counts are not match appearances or full season performance. Counts differ from other sources and stop in 2022. Need inspect original Kaggle dataset, collection method, row quality and license. | **Supplementary only**, after validation. Do not use as the canonical goals total without reconciliation. |
| **Cristiano Ronaldo Club Goals** — https://github.com/azminewasi/Cristiano-Ronaldo-Club-Goals | Goal-level CSV with season, competition, date, club, opponent, result, position, minute, goal type and assist fields; around 700 rows. | Rich goal-event detail and competition-level breakdowns. | Ronaldo only; goal records do not provide appearances/minutes denominators. Fan-maintained dataset; source and license need checking. | Supplementary Ronaldo goal audit only; pair with an equivalent Messi source before comparing. |
| **Cristiano Ronaldo Career Intelligence** — https://github.com/JunayedParves/ronaldo-career-intelligence | Unofficial career dashboard and CSVs: season/competition statistics, 1,343 match records, goal records, international/tournament and trophy files; README says data through 29 Oct 2026. | Broad and granular CR7 coverage; documents friendlies, assist definitions, missingness, source disagreement and 54 data-quality checks. | Ronaldo only. README says its data spine comes from MessivsRonaldo.app, which has no stated data license; raw source snapshots are not published. Some data sources are single-source or not independently cross-checked. | **Cross-check and methodology reference only**, not an independent primary source. |
| **Messi vs Ronaldo season comparison site** — https://messivsronaldo.football/stats/season | Displays season-level goals, assists, appearances and per-competition breakdowns from 2002/03 onward. | Convenient paired comparison and potential reconciliation checklist. | Public page does not by itself establish a downloadable dataset, transparent row-level provenance, or reuse license. | Use as a **secondary comparison check only**; verify every figure against traceable sources. |
| **FootyStats CSV database** — https://footystats.org/download-stats-csv | Advertises player, team, league and match CSVs across 1,756 leagues/cups and 193 countries; player fields include minutes, appearances, goals, assists and per-90 metrics. | Large structured database and CSV export; useful for broader competition coverage. | Full downloads require Premium; availability varies by league/statistic. Need check historical season depth, player-level coverage and licensing before purchase/use. | **Potential paid fallback** if open sources leave important gaps; do not purchase until coverage for both players is confirmed. |
| **European Football Player Statistics (1996–2025)** — https://seangularity.gumroad.com/l/football-data-set | Advertises 551,458 player-season rows across eight European leagues, plus 85,978 national-team rows. | Claims long historical coverage and standardized player-season-club records. | Commercial download; compiled from multiple sources, so source-by-source provenance, definitions, completeness, license and sample records must be checked before treating it as reliable. | **Unverified paid candidate**; do not purchase or treat as authoritative without provenance review. |
| **Statto** — https://www.statto.com/ | Historical results database for English and Scottish league/cup football and additional European/international competitions. | Long historical match-results coverage. | Primarily match/team results and standings; not established as a comprehensive player-season goals/assists database. | Contextual match verification only, not a primary player-stat source. |

## Recommended source strategy

Use multiple sources by metric rather than forcing one dataset to answer every question:

1. **Core season comparison:** FBref player-season tables where both players have comparable league coverage. Capture competition, team, season, minutes, appearances, starts, goals, assists, non-penalty goals and penalties.
2. **Independent match-level cross-check:** Evaluate 11footy for overlapping league, UEFA and national-team matches. Check its player coverage and license before use.
3. **Advanced metrics:** Use Understat for xG/xA and shot metrics from 2014/15 onward, with league-only scope stated.
4. **Selected tactical analysis:** Use StatsBomb Open Data only for competitions/seasons where the actual match files exist. Do not extrapolate selected match coverage to full seasons.
5. **Goal-event details:** Use paired Messi/Ronaldo goal logs as supplementary event data only after matching them to official competition records and checking the source/license.
6. **International and trophies:** Verify against FIFA, UEFA, national federations and official competition records; keep national-team matches separate from club matches.
7. **Unverified or paid sources:** Do not purchase datasets until sample records, both players' coverage, definitions, provenance and reuse rights are confirmed.

## Required validation before importing any dataset

- Confirm the exact player identity using stable player IDs where available.
- List seasons and competitions covered for each player separately.
- Check that the two players have comparable competition scopes.
- Detect duplicate player-season-club-competition records and duplicated match/goal events.
- Reconcile goal totals against official competition/club/national-team records where possible.
- Check whether assists use the same definition across sources; if not, keep separate fields.
- Preserve unknown values as NULL, never zero.
- Record source URL, retrieval date, dataset version/commit, license, field definitions and any transformation.
- Keep club and international statistics separate; identify friendlies explicitly.
- Do not claim complete career totals unless the underlying competition and season coverage supports that claim.

## Current collection status

No player statistics have been entered into the project's canonical dataset yet. This is intentional: candidate sources must first be checked for coverage, definitions, provenance and reuse rights.

## Key references reviewed

- FBref Player Comparison Finder: https://fbref.com/en/stathead/player_comparison.cgi
- FBref Stathead player-season results: https://www.sports-reference.com/stathead/fbref/player-season-finder.cgi
- 11footy dataset and license: https://github.com/fm-devlab/11footy-dataset
- Understat aggregated player statistics: https://github.com/vibedatascience/understat_players_aggregated
- StatsBomb Open Data: https://github.com/statsbomb/open-data
- Messi season-by-season StatsBomb extraction and caveats: https://github.com/colinspel/messi-season-by-season
- Paired Messi/Ronaldo goal logs project: https://github.com/INFO-526-S24/project-final-GraphicalGeniuses
- Ronaldo career dataset project and caveats: https://github.com/JunayedParves/ronaldo-career-intelligence
- FootyStats CSV downloads: https://footystats.org/download-stats-csv
- Statto database overview: https://www.statto.com/home/about/