import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_FILE = BASE / "superpipe.sqlite3"


# Pattern: Facade — one interface for database access.
class SuperPipeDB:

    def __init__(self, path=DB_FILE):
        self.path = path

    def query(self, sql, values=()):
        """Execute a SQL query and return its results."""
        conn = sqlite3.connect(self.path)

        try:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(sql, values).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    def get_years(self):
        """Return all available competition years."""
        return self.query("""
            SELECT DISTINCT year
            FROM runs
            ORDER BY year
        """)

    def get_athletes(self):
        """Return all recorded athletes."""
        return self.query("""
            SELECT DISTINCT athlete
            FROM runs
            ORDER BY athlete
        """)
    def get_athlete_summary(self, athlete):
        """Calculate an athlete's recorded final-run statistics."""
        results = self.query("""
            SELECT
                COUNT(*) AS total_runs,
                MAX(score) AS best_score,
                ROUND(AVG(score), 2) AS average_score,
                CASE
                    WHEN COUNT(*) >= 2
                    THEN ROUND(MAX(score) - MIN(score), 2)
                    ELSE NULL
                END AS score_range
            FROM runs
            WHERE athlete = ? AND round = 'final'
        """, (athlete,))

        return results[0]
    
    def get_runs(self):
        """Return all recorded competition runs."""
        return self.query("""
            SELECT *
            FROM runs
            ORDER BY year, athlete, round, run
        """)

    def get_athlete_runs(self, athlete):
        """Return competition runs for one athlete."""
        return self.query("""
            SELECT *
            FROM runs
            WHERE athlete = ?
            ORDER BY year, round, run
        """, (athlete,))

    def get_year_runs(self, year):
        """Return all runs from a selected year."""
        return self.query("""
            SELECT *
            FROM runs
            WHERE year = ?
            ORDER BY athlete, round, run
        """, (year,))

    def get_final_scores(self):
        """Return recorded final-run scores grouped by athlete."""
        rows = self.query("""
            SELECT athlete, score
            FROM runs
            WHERE round = 'final'
            ORDER BY year, athlete, run
        """)

        athletes = {}

        for row in rows:
            athletes.setdefault(
                row["athlete"], []
            ).append(row["score"])

        return athletes

    def get_leaderboard(self):
        """Rank athletes by their highest recorded final score."""
        return self.query("""
            SELECT
                athlete,
                COUNT(*) AS total_runs,
                MAX(score) AS best_score,
                ROUND(AVG(score), 2) AS average_score,
                CASE
                    WHEN COUNT(*) >= 2
                    THEN ROUND(MAX(score) - MIN(score), 2)
                    ELSE NULL
                END AS score_range
            FROM runs
            WHERE round = 'final'
            GROUP BY athlete
            ORDER BY best_score DESC, athlete
        """)