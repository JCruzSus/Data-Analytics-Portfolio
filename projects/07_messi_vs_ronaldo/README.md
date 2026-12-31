# Messi vs. Ronaldo: All-Time Career Stats

**Interactive Tableau dashboard:** [Open Messi vs. Ronaldo: All Time Stats](https://public.tableau.com/views/MessivsRonaldoAllTimeStats/MessivsRonaldoAllTimeStats?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

## Project overview

This project compares Lionel Messi and Cristiano Ronaldo using senior career statistics, club-by-club performance, calendar-year goals, cumulative goals by age, and per-game scoring and goal contributions. It combines Python analysis, SQL queries, Tableau-ready CSV outputs, and an interactive Tableau Public dashboard.

**Research question:** Does the answer to "who is better?" change depending on which performance metrics are emphasized?

## Headline findings from the current project dataset

| Metric | Lionel Messi | Cristiano Ronaldo |
|---|---:|---:|
| Appearances | 1,187 | 1,352 |
| Goals | 937 | 992 |
| Assists | 428 | 263 |
| Goals per appearance | 0.789 | 0.734 |
| Goals + assists per appearance | 1.15 | 0.93 |
| Penalty goals | 115 | 186 |
| Champions League goals | 129 | 140 |
| Team trophies | 47 | 38 |
| Ballon d'Or awards | 8 | 5 |

These figures reproduce the project's manually assembled source snapshot and calculations. They are not presented as independently audited official career totals. Assist definitions and trophy-counting rules can vary across providers.

## Key takeaways

- Ronaldo leads the supplied career goal total (992 vs. 937).
- Messi has the higher goals-per-appearance rate (0.789 vs. 0.734).
- Messi has the higher assists-per-appearance rate (0.36 vs. 0.19 using the supplied totals).
- Messi's total goal contributions per appearance are approximately 1.15, compared with Ronaldo's 0.93.
- Ronaldo's highest goal-contribution rate by team in the supplied team split is Real Madrid (1.30 per appearance); Messi's is Inter Miami (1.31).
- The age-based cumulative-goal chart compares scoring trajectories while accounting for the players' different birth years.

## Dashboard

The Tableau dashboard includes:
- Goals + assists per game by team
- Career goals and assists totals
- Cumulative goals by age
- Goals per game

[View the interactive Tableau dashboard](https://public.tableau.com/views/MessivsRonaldoAllTimeStats/MessivsRonaldoAllTimeStats?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

## Tools and methods

- **Python:** pandas, NumPy, Matplotlib, Jupyter Notebook
- **SQL:** SQLite, aggregation, window functions, ranking
- **Tableau:** interactive dashboard and exported analysis tables
- **Analysis:** career totals, per-game rates, club/country splits, calendar-year scoring, cumulative goals by age, and randomized metric-weight sensitivity analysis

## Repository structure

- `notebooks/messi_vs_ronaldo.ipynb` — analysis notebook
- `sql/queries.sql` — SQL queries used to create summary tables
- `data/processed/splits.csv` — player/team/country split data
- `data/processed/career_totals.csv` — career summary
- `data/processed/yearly_goals.csv` — calendar-year goal counts
- `data/processed/goals_by_age.csv` — age and cumulative-goal series
- `data/processed/best_teams.csv` — ranked team goal-contribution rates
- `data/processed/other.csv` — additional comparison metrics

## Data source and limitations

The notebook identifies [messivsronaldo.lol](https://messivsronaldo.lol/) as the fan-maintained tracker used for the manually entered senior-match data, with Champions League goal figures also cross-referenced to [messixronaldo.com](https://messixronaldo.com/). The data snapshot is labeled 30 December 2026 in the submitted project materials.

Important limitations:
- This is a fan-maintained source, not an official league, club, FIFA, or UEFA database.
- Assists are especially definition-sensitive and differ across providers.
- The supplied data does not adjust for minutes played, opponent strength, league strength, tactical role, or team quality.
- Team trophies and awards depend on counting rules and team context.
- The random-weighting exercise is illustrative; the metrics overlap and the result depends on the metric set and weighting distribution.
- Both players' careers and source totals can change. The snapshot date should be retained when presenting results.

The project is best understood as an exploratory comparison of a documented source snapshot—not a definitive proof of who is the better player.

## Reproduce

Install dependencies:

```bash
pip install pandas numpy matplotlib jupyter
```

Open `notebooks/messi_vs_ronaldo.ipynb` and run the cells. The SQL outputs can be regenerated using `sql/queries.sql` and the source CSV files.
