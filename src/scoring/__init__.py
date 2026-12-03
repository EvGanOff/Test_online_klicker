from collections.abc import Iterable
from dataclasses import dataclass
from math import isfinite

from collectors import Task
from config import Settings


@dataclass(frozen=True)
class ScoredTask:
    task: Task
    rub_per_hour: float


def rank_tasks(tasks: Iterable[Task], settings: Settings) -> list[ScoredTask]:
    ranked = []
    for task in tasks:
        if not isfinite(task.estimated_minutes) or task.estimated_minutes <= 0:
            continue
        if not isfinite(task.reward_rub) or task.reward_rub < 0:
            continue
        rate = task.reward_rub / task.estimated_minutes * 60
        if isfinite(rate) and rate >= settings.min_rub_per_hour:
            ranked.append(ScoredTask(task, rate))

    ranked.sort(key=lambda item: item.rub_per_hour, reverse=True)
    return ranked[:settings.top_limit]
