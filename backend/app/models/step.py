from dataclasses import dataclass


@dataclass(slots=True)
class Step:
    index: int
    text: str
    duration_seconds: int | None = None