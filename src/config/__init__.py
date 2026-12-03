from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    min_rub_per_hour: float = 100.0
    top_limit: int = 5
