# Messi vs. Ronaldo: The Data Behind the Debate

A balanced, reproducible comparison of Lionel Messi and Cristiano Ronaldo across career performance, season-by-season trends, and peak seasons.

## Research question

How do Messi and Ronaldo compare when scoring, playmaking, playing time, efficiency, international performance, and achievements are evaluated together?

## Project status

**Phase 1 — Project design and methodology.** No player-level dataset or findings have been published yet. Statistics will be collected, validated, and documented before conclusions are drawn.

## Planned analysis

1. Career comparison using clearly defined and consistently covered competitions.
2. Season-by-season comparison to show changes over time.
3. Peak-season comparison using a pre-defined, balanced performance index.
4. Separate international performance and achievement summaries.

## Planned metrics

- Scoring: goals, non-penalty goals, goals per 90, minutes per goal.
- Playmaking: assists and assists per 90, where source definitions are comparable.
- Playing time: appearances, starts, minutes.
- Efficiency: shot conversion and other shot metrics only where comparable coverage exists.
- International: appearances, goals, assists, analyzed separately from club data.
- Achievements: major trophies and individual awards, with source and counting rules documented.

## Methodology and fairness rules

- Do not compare all-competition totals for one player against league-only totals for the other.
- Keep club and international statistics in separate datasets and report them separately.
- Use per-90 rates alongside totals to account for differences in playing time.
- Retain missing values as missing; never convert unavailable statistics to zero.
- Document each metric's definition, competition coverage, and source.
- Do not combine incompatible assist definitions or incomplete historical coverage without clearly labeling the limitation.
- Define peak seasons using the same scoring formula for both players before inspecting the winners.
- Treat trophies and awards as contextual achievements, not direct measures of individual performance.

## Peak-season index (planned)

The initial index will use season-level, standardized measures:
- 35% non-penalty goals per 90
- 30% assists per 90
- 20% goal contributions per 90
- 15% availability (minutes played relative to a documented season maximum or full-season reference)

The index will only be calculated when the required components are available for both players under the same competition scope. We will test sensitivity to alternative weights and publish the formula. This is an analytical design choice, not an objective definition of player quality.

## Folder guide

- `data/raw/`: source downloads kept unchanged, with source notes.
- `data/processed/`: cleaned and standardized analysis files.
- `notebooks/`: Python exploration, validation, and analysis.
- `sql/`: schema and analytical queries.
- `dashboard/`: Tableau assets and dashboard documentation.
- `outputs/`: exported summary tables and charts.

## Sources to evaluate

- [FBref Stathead player comparison](https://fbref.com/en/stathead/player_comparison.cgi): useful for standardized domestic-league comparisons, including playing time, goals, assists, and per-90 rates. Its displayed coverage is not a complete record of every senior appearance; see its coverage note.
- [StatsBomb Open Data](https://github.com/statsbomb/open-data): event-level data for selected competitions and matches. Coverage is selective, not a complete historical dataset for either player.
- Official competition and national-team sources: to verify competition participation, international records, trophies, and awards.

Source availability, licensing, attribution requirements, and collection method will be checked before files are added. Do not scrape sites in ways that violate their terms.

## Limitations

The players competed in different leagues, teams, tactical systems, positions, and eras. Data availability and metric definitions vary across competitions and seasons. This project can compare documented statistical records; it cannot objectively prove who is the universally "better" footballer.

## Reproducibility

The project will include source citations, data dictionaries, cleaning steps, validation checks, SQL queries, and notebook outputs. Raw source files will not be silently overwritten by processed data.
