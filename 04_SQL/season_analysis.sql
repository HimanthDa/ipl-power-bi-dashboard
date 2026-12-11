-- SQLite queries over the match and delivery tables loaded by run_analysis.py.
-- Super Overs are excluded. Half-centuries count innings from 50 to 99.

CREATE VIEW innings_batting AS
SELECT
    m.season_id,
    d.match_id,
    d.innings,
    d.batter,
    d.batting_team,
    SUM(d.batter_runs) AS runs,
    SUM(CASE WHEN d.batter_runs = 4 THEN 1 ELSE 0 END) AS fours,
    SUM(CASE WHEN d.batter_runs = 6 THEN 1 ELSE 0 END) AS sixes
FROM deliveries AS d
JOIN matches AS m ON m.match_id = d.match_id
WHERE d.is_super_over = 0 AND NULLIF(d.batter, '') IS NOT NULL
GROUP BY m.season_id, d.match_id, d.innings, d.batter, d.batting_team;

CREATE VIEW season_batting_totals AS
SELECT
    season_id,
    SUM(fours) AS fours,
    SUM(sixes) AS sixes,
    SUM(CASE WHEN runs BETWEEN 50 AND 99 THEN 1 ELSE 0 END) AS half_centuries,
    SUM(CASE WHEN runs >= 100 THEN 1 ELSE 0 END) AS centuries
FROM innings_batting
GROUP BY season_id;

CREATE VIEW season_batting_leaderboards AS
WITH player_totals AS (
    SELECT
        season_id,
        batter,
        SUM(runs) AS runs,
        SUM(fours) AS fours,
        SUM(sixes) AS sixes,
        SUM(CASE WHEN runs BETWEEN 50 AND 99 THEN 1 ELSE 0 END) AS half_centuries,
        SUM(CASE WHEN runs >= 100 THEN 1 ELSE 0 END) AS centuries
    FROM innings_batting
    GROUP BY season_id, batter
), metrics AS (
    SELECT season_id, batter, runs, 'Fours' AS metric, fours AS total, 10 AS row_limit FROM player_totals
    UNION ALL SELECT season_id, batter, runs, 'Sixes', sixes, 10 FROM player_totals
    UNION ALL SELECT season_id, batter, runs, 'Half-centuries', half_centuries, 5 FROM player_totals
    UNION ALL SELECT season_id, batter, runs, 'Centuries', centuries, 5 FROM player_totals
), ranked AS (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY season_id, metric
            ORDER BY total DESC, runs DESC, batter
        ) AS rank_in_season
    FROM metrics
    WHERE total > 0
)
SELECT season_id, metric, rank_in_season, batter, total, runs
FROM ranked
WHERE rank_in_season <= row_limit;
