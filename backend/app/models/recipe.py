from dataclasses import dataclass, field

from app.models.ingredient import Ingredient
from app.models.step import Step


@dataclass(slots=True)
class Recipe:
    id: str
    name: str
    steps: list[Step]
    description: str = ""
    ingredients: list[Ingredient] = field(default_factory=list)
    category: str = ""
    difficulty: str = ""
    estimated_time: int | None = None
    servings: int | None = None
    tags: list[str] = field(default_factory=list)
    created_at: str | None = None
    updated_at: str | None = None