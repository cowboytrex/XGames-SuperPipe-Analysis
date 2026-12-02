# XGames-SuperPipe-Analysis

A Flask dashboard for exploring recorded Women's Ski SuperPipe final-run scores from 2024–2026. Compare athletes by highest run score, average score, or consistency, measured as the gap between their highest and lowest scores.

## Run the web app locally

The app runs locally for this milestone so you can build and inspect the SQLite database from the included CSV. Install Python 3, then open a terminal in the project folder.

### macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install Flask
.venv/bin/python migrate.py
.venv/bin/python -m flask --app app run
```

### Windows (PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install Flask
.\.venv\Scripts\python.exe migrate.py
.\.venv\Scripts\python.exe -m flask --app app run
```

## Explore the app

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

1. Start at **Overview** for a summary of the recorded results.
2. Go to **Athletes** and open an athlete profile to see their run history.
3. Visit **Leaderboard** to compare athletes.
4. Open **Runs** and filter the competition records by year.
5. Go to **Analysis** and switch between highest score, highest average, and consistency.

## Design patterns

- **Facade** in `model.py` gives the Flask routes one interface for accessing SQLite. The model owns the app's database queries.
- **Strategy** in `strategies.py` lets the app switch between scoring rules for the same dataset.

## Data, tests, and optional graphs

- `data/superpipe_runs.csv` contains the recorded final-run scores. `migrate.py` imports them into `superpipe.sqlite3`.
- Scores come from X Games and PRIME Skiing. Coverage is incomplete, and one 2025 score remains disputed.
- Run `test_superpipe.py` with the virtual environment's Python to execute the 11 self-checks.
- To print the original analysis and generate graphs, use the same Python executable to run `-m pip install matplotlib`, then run `analysis.py`.