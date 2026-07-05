from dataclasses import dataclass

from app.models.step import Step


@dataclass(slots=True)
class Recipe:
    id: str
    name: str
    steps: list[Step]