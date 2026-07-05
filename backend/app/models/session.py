from dataclasses import dataclass


@dataclass(slots=True)
class CookingSession:
    recipe_id: str
    current_step: int = 0
    is_active: bool = True