
import csv
import sqlite3
from pathlib import Path
from contextlib import closing

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "superpipe_runs.csv"
DB_FILE = BASE / "superpipe.sqlite3"


def migrate():
    """Synchronize SuperPipe run scores from CSV into SQLite."""

    with closing(sqlite3.connect(DB_FILE)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS runs (
                    year INTEGER NOT NULL,
                    athlete TEXT NOT NULL,
                    round TEXT NOT NULL,
                    run INTEGER NOT NULL,
                    score REAL NOT NULL,
                    PRIMARY KEY (year, athlete, round, run)
                )
            """)

            # Remove old records before importing the CSV.
            conn.execute("DELETE FROM runs")

            with open(
                DATA_FILE, "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    conn.execute("""
                        INSERT INTO runs
                        (year, athlete, round, run, score)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        int(row["year"]),
                        row["athlete"],
                        row["round"],
                        int(row["run"]),
                        float(row["score"])
                    ))

            count = conn.execute(
                "SELECT COUNT(*) FROM runs"
            ).fetchone()[0]

    print(f"Database synchronized: {DB_FILE}")
    print(f"Total recorded runs: {count}")


if __name__ == "__main__":
    migrate()
