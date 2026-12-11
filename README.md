# IPL Data Analysis 2008–2026

An interactive cricket analytics project covering **19 IPL seasons**, **1,243 matches**, and **295,669 deliveries**. Filter by season to compare league standings, batting milestones, player performance, and the two finalists’ playing XIs.

[Download the dashboard](05_PowerBI/IPL-Analysis-Dashboard.pbix) · [Screenshots](06_Screenshots) · [SQL analysis](04_SQL) · [Power BI setup](05_PowerBI)

## Dashboard preview

![2026 season dashboard showing the finalists, league table, season KPIs, and player award cards](06_Screenshots/01-season-overview.png)

| Report page | What it shows |
| --- | --- |
| [Season overview](06_Screenshots/01-season-overview.png) | League standings with team logos, champions and runners-up, and Orange and Purple Cap cards |
| [Top Sixes](06_Screenshots/02-top-sixes.png) and [Top Fours](06_Screenshots/03-top-fours.png) | Top 10 players for each boundary type |
| [Top Fifties](06_Screenshots/04-top-fifties.png) and [Top Centuries](06_Screenshots/05-top-centuries.png) | Top 5 players by innings of 50–99 or 100+ runs |
| [Final Lineups](06_Screenshots/06-final-lineups.png) | Both starting XIs, the Impact Players used, and the players they replaced where available |

## Project structure

| Folder | Contents |
| --- | --- |
| [01_Raw_Data](01_Raw_Data) | Original 2020 match-level sample |
| [02_Cleaned_Data](02_Cleaned_Data) | Standardized match CSVs for every season from 2008 to 2026 |
| [03_Merged_Data](03_Merged_Data) | Full match, delivery, player, and team input tables |
| [04_SQL](04_SQL) | SQLite views and a Python runner for batting totals and rankings |
| [05_PowerBI](05_PowerBI) | Dashboard, editable Power BI project, and setup guide |
| [06_Screenshots](06_Screenshots) | Previews of all six report pages |

## Tools and workflow

- **Power Query (M)** imports and types the CSVs and aggregates delivery records into batting leaderboards.
- **DAX and Power BI** calculate season KPIs and drive six report pages with a synced season slicer and navigation buttons.
- **Python and SQLite** validate the match-to-delivery join and reproduce the boundary and milestone totals using aggregation and window functions.
- **PBIP, PBIR, and TMDL** provide editable report and semantic model definitions.

## Getting started

1. Download the [PBIX dashboard](05_PowerBI/IPL-Analysis-Dashboard.pbix) and open it in Power BI Desktop. The imported data is included, and the report opens on 2026.
2. Pick a season. Use the page tabs or **Ctrl+click** a dashboard button to explore the rankings and final lineups.
3. Follow the [Power BI setup guide](05_PowerBI) to edit or refresh the project. Run `python 04_SQL/run_analysis.py` from the repository root to reproduce the SQL analysis.

The 2026 final lineups were checked against the [official IPL scorecard](https://www.iplt20.com/matches/8c6b3b7b-d2c6-482e-936e-9454d7ee0eb2/More/scorecard).
