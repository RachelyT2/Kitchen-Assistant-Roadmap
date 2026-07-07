from dataclasses import dataclass


@dataclass(slots=True)
class Ingredient:
    name: str
    quantity: str
    unit: str | None = None
