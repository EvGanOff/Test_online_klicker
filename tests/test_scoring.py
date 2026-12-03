import unittest

from bot import format_top_tasks
from collectors import Task, collect_demo_tasks
from config import Settings
from scoring import rank_tasks


class ScoringTest(unittest.TestCase):
    def test_filters_and_limits_results_by_hourly_rate(self):
        tasks = collect_demo_tasks()
        tasks.extend([
            Task("Граница порога", "Проверка", "https://example.com/3", 10, 6),
            Task("Нулевая оценка времени", "Проверка", "https://example.com/4", 50, 0),
        ])
        ranked = rank_tasks(reversed(tasks), Settings(min_rub_per_hour=100, top_limit=2))
        self.assertEqual([item.rub_per_hour for item in ranked], [180, 100])
        self.assertEqual(len(rank_tasks(tasks, Settings(top_limit=1))), 1)

    def test_message_includes_rate_and_link(self):
        message = format_top_tasks(rank_tasks(collect_demo_tasks(), Settings()))
        self.assertIn("180.00 ₽/час", message)
        self.assertIn("https://example.com/1", message)
        self.assertNotIn("https://example.com/2", message)

    def test_empty_results(self):
        self.assertEqual(
            format_top_tasks(rank_tasks([], Settings())),
            "Нет заданий, проходящих порог дохода.",
        )
