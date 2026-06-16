from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    title: str
    done: bool = False


def completion_percent(tasks: list[Task]) -> int:
    if not tasks:
        return 0
    completed = sum(task.done for task in tasks)
    return round(completed / len(tasks) * 100)


def pending_titles(tasks: list[Task]) -> list[str]:
    return [task.title for task in tasks if not task.done]
