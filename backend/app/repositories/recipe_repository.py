from app.models.recipe import Recipe


class RecipeRepository:
    """
    In-memory repository for recipes (MVP stage).
    Later this will be replaced by a DB layer.
    """

    def __init__(self):
        self._recipes: dict[str, Recipe] = {}

    def add(self, recipe: Recipe) -> None:
        self._recipes[recipe.id] = recipe

    def get(self, recipe_id: str) -> Recipe | None:
        return self._recipes.get(recipe_id)

    def list(self) -> list[Recipe]:
        return list(self._recipes.values())