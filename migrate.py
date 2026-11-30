import csv
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "superpipe_runs.csv"
DB_FILE = BASE / "superpipe.sqlite3"


def migrate():
    """Import SuperPipe run scores from CSV into SQLite."""

    with sqlite3.connect(DB_FILE) as conn:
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

        with open(DATA_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                conn.execute("""
                    INSERT OR REPLACE INTO runs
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

    print(f"Database created: {DB_FILE}")
    print(f"Total recorded runs: {count}")


if __name__ == "__main__":
    migrate()