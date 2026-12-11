# SQL analysis

Run `python 04_SQL/run_analysis.py` from the repository root with Python 3.10 or newer. It loads match and delivery records from [Merged Data](../03_Merged_Data) into SQLite and validates coverage and the match join.

[`season_analysis.sql`](season_analysis.sql) groups runs by innings, counts boundaries and milestones, and uses `ROW_NUMBER()` to rank batters within a season.
