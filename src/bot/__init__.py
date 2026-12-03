from scoring import ScoredTask


def format_top_tasks(tasks: list[ScoredTask]) -> str:
    if not tasks:
        return "Нет заданий, проходящих порог дохода."

    lines = ["Топ заданий UNU"]
    for item in tasks:
        task = item.task
        lines.append(
            f"{task.title} ({task.kind}) — {item.rub_per_hour:.2f} ₽/час\n"
            f"{task.reward_rub:g} ₽ · {task.estimated_minutes:g} мин · {task.url}"
        )
    return "\n\n".join(lines)
