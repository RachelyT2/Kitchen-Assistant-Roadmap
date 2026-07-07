from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeRepository


def seed_recipes(repo: RecipeRepository) -> None:
    cake = Recipe(
        id="cake-1",
        name="Simple Cake",
        steps=[
            Step(index=0, text="Mix ingredients"),
            Step(index=1, text="Preheat oven"),
            Step(index=2, text="Bake for 30 minutes"),
        ],
    )

    repo.create(cake)