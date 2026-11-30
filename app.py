from flask import Flask, render_template, request, abort

from model import SuperPipeDB
from strategies import analyze, STRATEGIES

app = Flask(__name__)
db = SuperPipeDB()


@app.get("/")
def index():
    runs = db.get_runs()
    leaderboard = db.get_leaderboard()

    athletes = {}

    for row in runs:
        if row["round"] == "final":
            athletes.setdefault(
                row["athlete"], []
            ).append(row["score"])

    summary = {
        "total_runs": len(runs),
        "total_athletes": len(db.get_athletes()),
        "total_years": len(db.get_years()),
        "highest_score": analyze(athletes, "highest_score"),
        "highest_average": analyze(athletes, "highest_average"),
        "most_consistent": analyze(athletes, "consistency"),
    }

    return render_template(
        "index.html",
        summary=summary,
        leaderboard=leaderboard
    )


@app.get("/athletes")
def athletes():
    return render_template(
        "athletes.html",
        athletes=db.get_athletes()
    )


@app.get("/athlete/<name>")
def athlete_profile(name):
    runs = db.get_athlete_runs(name)

    if not runs:
        abort(404)

    summary = db.get_athlete_summary(name)

    return render_template(
        "athlete.html",
        name=name,
        runs=runs,
        summary=summary
    )


@app.get("/leaderboard")
def leaderboard():
    return render_template(
        "leaderboard.html",
        leaderboard=db.get_leaderboard()
    )


@app.get("/runs")
def runs():
    year = request.args.get("year", type=int)

    if year is None:
        records = db.get_runs()
    else:
        records = db.get_year_runs(year)

    return render_template(
        "runs.html",
        runs=records,
        years=db.get_years(),
        selected_year=year
    )


@app.get("/analysis")
def performance_analysis():
    strategy = request.args.get("strategy", "consistency")

    if strategy not in STRATEGIES:
        abort(400)

    athletes = {}

    for row in db.get_runs():
        if row["round"] == "final":
            athletes.setdefault(
                row["athlete"], []
            ).append(row["score"])

    winners = analyze(athletes, strategy)

    return render_template(
        "analysis.html",
        strategy=strategy,
        winners=winners,
        strategies=STRATEGIES.keys()
    )


if __name__ == "__main__":
    app.run(debug=True)