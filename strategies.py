from superpipe import (
    highest_single_score,
    highest_average,
    most_consistent,
)


# Pattern: Strategy — interchangeable performance analysis functions.
STRATEGIES = {
    "highest_score": highest_single_score,
    "highest_average": highest_average,
    "consistency": most_consistent,
}


def analyze(athletes, strategy):
    """Apply the selected performance analysis strategy."""

    if strategy not in STRATEGIES:
        raise ValueError(f"Unknown strategy: {strategy}")

    return STRATEGIES[strategy](athletes)