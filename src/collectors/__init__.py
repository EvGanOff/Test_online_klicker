from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    title: str
    kind: str
    url: str
    reward_rub: float
    estimated_minutes: float


def collect_demo_tasks() -> list[Task]:
    return [
        Task("Проверить описание", "Проверка", "https://example.com/1", 15, 5),
        Task("Сверить данные", "Сверка", "https://example.com/2", 8, 8),
    ]
