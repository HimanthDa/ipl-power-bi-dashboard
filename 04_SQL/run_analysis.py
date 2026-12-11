"""Load the repository snapshot into an in-memory SQLite database and run the SQL."""

import csv
import io
import sqlite3
from pathlib import Path
import sys
from zipfile import ZipFile


def read_matches(data_folder):
    with (data_folder / "ipl_matches_data.csv").open(encoding="utf-8-sig", newline="") as source:
        for match in csv.DictReader(source):
            yield (
                int(match["match_id"]), int(match["season_id"]), match["venue"],
                match["toss_winner"], match["match_winner"], match["stage"],
            )


def read_deliveries(data_folder):
    with ZipFile(data_folder / "ball_by_ball_data.zip") as archive:
        with archive.open("ball_by_ball_data.csv") as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8-sig", newline="") as source:
                for delivery in csv.DictReader(source):
                    yield (
                        int(delivery["match_id"]), int(delivery["innings"]),
                        delivery["batter"], delivery["team_batting"],
                        int(delivery["batter_runs"]), int(delivery["is_super_over"]),
                    )


def main():
    sql_folder = Path(__file__).resolve().parent
    data_folder = sql_folder.parent / "03_Merged_Data"

    with sqlite3.connect(":memory:") as database:
        database.executescript("""
            CREATE TABLE matches (
                match_id INTEGER PRIMARY KEY,
                season_id INTEGER NOT NULL,
                venue TEXT,
                toss_winner TEXT,
                match_winner TEXT,
                stage TEXT
            );
            CREATE TABLE deliveries (
                match_id INTEGER NOT NULL,
                innings INTEGER NOT NULL,
                batter TEXT,
                batting_team TEXT,
                batter_runs INTEGER NOT NULL,
                is_super_over INTEGER NOT NULL
            );
        """)
        database.executemany("INSERT INTO matches VALUES (?, ?, ?, ?, ?, ?)", read_matches(data_folder))
        database.executemany("INSERT INTO deliveries VALUES (?, ?, ?, ?, ?, ?)", read_deliveries(data_folder))
        database.execute("CREATE INDEX deliveries_match_id ON deliveries(match_id)")
        database.executescript((sql_folder / "season_analysis.sql").read_text(encoding="utf-8"))

        checks = database.execute("SELECT COUNT(*), COUNT(DISTINCT season_id) FROM matches").fetchone()
        deliveries = database.execute("SELECT COUNT(*) FROM deliveries").fetchone()[0]
        unmatched = database.execute("""
            SELECT COUNT(*) FROM deliveries AS d
            LEFT JOIN matches AS m ON m.match_id = d.match_id
            WHERE m.match_id IS NULL
        """).fetchone()[0]
        print(f"{checks[0]:,} matches, {deliveries:,} deliveries, {checks[1]} seasons, {unmatched} unmatched deliveries")
        print()
        for view, ordering in (
            ("season_batting_totals", "season_id DESC"),
            ("season_batting_leaderboards", "season_id DESC, metric, rank_in_season"),
        ):
            print(view)
            rows = database.execute(
                f"SELECT * FROM {view} WHERE season_id = (SELECT MAX(season_id) FROM matches) ORDER BY {ordering}"
            )
            output = csv.writer(sys.stdout, lineterminator="\n")
            output.writerow(column[0] for column in rows.description)
            output.writerows(rows)
            print()


if __name__ == "__main__":
    main()
