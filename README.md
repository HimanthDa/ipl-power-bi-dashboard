# IPL Analysis Dashboard (2008–2026)

An interactive Power BI report for exploring Indian Premier League seasons, results, and player performance. The imported model contains 1,243 matches and 295,669 delivery records across 19 seasons.

## Open the dashboard

1. Download [IPL-Analysis-Dashboard.pbix](./IPL-Analysis-Dashboard.pbix) from this repository.
2. Open it in [Power BI Desktop](https://www.microsoft.com/en-us/download/details.aspx?id=58494). The report starts on the 2026 season and includes the imported data.
3. Pick a season. Use the page tabs or **Ctrl+click** the buttons on the dashboard to open the leaderboards and final lineups.

## What’s inside

- League-stage standings, team logos, and season-level KPIs.
- Orange Cap and Purple Cap results, plus rankings for sixes, fours, half-centuries, and centuries.
- Starting XIs for both finalists, with the Impact Players used and whom they replaced where applicable.
- A shared season filter across the dashboard and its five detail pages.

The report uses Power Query (M) for CSV import and leaderboard preparation, and DAX for interactive calculations. Opening the report uses the embedded snapshot. Refreshing it on another computer requires updating the CSV source paths in Power Query. Some images are loaded from external URLs.
