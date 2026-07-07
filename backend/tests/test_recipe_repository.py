from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeRepository


def make_recipe(recipe_id: str = "recipe-1") -> Recipe:
    return Recipe(
        id=recipe_id,
        name="Pasta",
        description="Simple pasta",
        ingredients=[Ingredient(name="Pasta", quantity="200", unit="g")],
        steps=[Step(index=1, text="Boil pasta", duration_seconds=600)],
    )


def test_repository_persists_recipes_to_json(tmp_path):
    storage_path = tmp_path / "recipes.json"
    repo = RecipeRepository(str(storage_path))

    recipe = make_recipe()
    repo.create(recipe)

    reloaded = RecipeRepository(str(storage_path))
    stored = reloaded.get(recipe.id)

    assert stored is not None
    assert stored.name == "Pasta"
    assert stored.steps[0].text == "Boil pasta"


def test_repository_delete_and_exists(tmp_path):
    storage_path = tmp_path / "recipes.json"
    repo = RecipeRepository(str(storage_path))

    recipe = make_recipe("recipe-2")
    repo.create(recipe)

    assert repo.exists(recipe.id) is True
    assert repo.delete(recipe.id) is True
    assert repo.exists(recipe.id) is False
