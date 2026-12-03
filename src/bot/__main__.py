from bot import format_top_tasks
from collectors import collect_demo_tasks
from config import Settings
from scoring import rank_tasks


def main() -> None:
    print(format_top_tasks(rank_tasks(collect_demo_tasks(), Settings())))


if __name__ == "__main__":
    main()
