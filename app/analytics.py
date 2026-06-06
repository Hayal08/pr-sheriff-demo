"""Intentionally broad analytics feature used in the demo."""

from collections import Counter
from dataclasses import dataclass
from datetime import date

from .tasks import Task


@dataclass(frozen=True)
class DailySnapshot:
    day: date
    opened: int
    completed: int


def count_by_status(tasks: list[Task]) -> dict[str, int]:
    counts = Counter("done" if task.done else "pending" for task in tasks)
    return {"done": counts["done"], "pending": counts["pending"]}


def completion_ratio(tasks: list[Task]) -> float:
    if not tasks:
        return 0.0
    return sum(task.done for task in tasks) / len(tasks)


def health_label(tasks: list[Task]) -> str:
    ratio = completion_ratio(tasks)
    if ratio >= 0.8:
        return "healthy"
    if ratio >= 0.5:
        return "watch"
    return "at-risk"


def summarize_snapshots(snapshots: list[DailySnapshot]) -> dict[str, int | float]:
    opened = sum(snapshot.opened for snapshot in snapshots)
    completed = sum(snapshot.completed for snapshot in snapshots)
    velocity = completed / len(snapshots) if snapshots else 0.0
    return {
        "days": len(snapshots),
        "opened": opened,
        "completed": completed,
        "velocity": velocity,
    }


def trend(snapshots: list[DailySnapshot]) -> str:
    if len(snapshots) < 2:
        return "insufficient-data"
    previous = snapshots[-2]
    current = snapshots[-1]
    previous_balance = previous.completed - previous.opened
    current_balance = current.completed - current.opened
    if current_balance > previous_balance:
        return "improving"
    if current_balance < previous_balance:
        return "declining"
    return "stable"


def weekly_digest(snapshots: list[DailySnapshot]) -> str:
    summary = summarize_snapshots(snapshots)
    return (
        f"{summary['days']} days: {summary['completed']} completed, "
        f"{summary['opened']} opened, trend {trend(snapshots)}"
    )


def busiest_day(snapshots: list[DailySnapshot]) -> date | None:
    if not snapshots:
        return None
    return max(snapshots, key=lambda snapshot: snapshot.opened + snapshot.completed).day


def completion_streak(snapshots: list[DailySnapshot]) -> int:
    streak = 0
    for snapshot in reversed(snapshots):
        if snapshot.completed <= 0:
            break
        streak += 1
    return streak
