import pytest
from fastapi.testclient import TestClient

from app.core.container import container
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeRepository
from app.services.recipe_service import RecipeSearchFilters, RecipeService
from main import app


@pytest.fixture
def client(tmp_path):
    repo = RecipeRepository(str(tmp_path / "recipes.json"))
    service = RecipeService(repo)
    container.recipe_repo = repo
    container.recipe_service = service
    return TestClient(app)


def make_recipe(recipe_id: str, name: str, *, category: str = "", difficulty: str = "", estimated_time: int | None = None, servings: int | None = None, tags: list[str] | None = None) -> Recipe:
    return Recipe(
        id=recipe_id,
        name=name,
        description=f"{name} description",
        category=category,
        difficulty=difficulty,
        estimated_time=estimated_time,
        servings=servings,
        tags=tags or [],
        ingredients=[Ingredient(name="Tomato", quantity="2", unit="pcs")],
        steps=[Step(index=1, text=f"Cook {name}")],
    )


def test_search_by_name(client):
    client.post(
        "/recipes",
        json={
            "name": "Pasta Primavera",
            "description": "A pasta dish",
            "ingredients": [{"name": "Tomato", "quantity": "2", "unit": "pcs"}],
            "steps": [{"index": 1, "text": "Cook pasta"}],
        },
    )
    client.post(
        "/recipes",
        json={
            "name": "Vegetable Soup",
            "description": "A soup",
            "ingredients": [{"name": "Carrot", "quantity": "2", "unit": "pcs"}],
            "steps": [{"index": 1, "text": "Cook soup"}],
        },
    )

    response = client.get("/recipes", params={"name": "pasta"})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Pasta Primavera"


def test_search_by_ingredient(client):
    client.post(
        "/recipes",
        json={
            "name": "Cheese Toast",
            "description": "Toast",
            "ingredients": [{"name": "Cheese", "quantity": "2", "unit": "slices"}],
            "steps": [{"index": 1, "text": "Toast"}],
        },
    )

    response = client.get("/recipes", params={"ingredient": "cheese"})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Cheese Toast"


def test_search_by_category_and_difficulty(client):
    client.post(
        "/recipes",
        json={
            "name": "Dinner Pasta",
            "description": "Dinner",
            "ingredients": [{"name": "Pasta", "quantity": "1", "unit": "box"}],
            "steps": [{"index": 1, "text": "Cook"}],
        },
    )

    response = client.get("/recipes", params={"category": "dinner", "difficulty": "easy"})
    assert response.status_code == 200
    assert len(response.json()) == 0


def test_search_by_time_and_servings(client):
    client.post(
        "/recipes",
        json={
            "name": "Quick Salad",
            "description": "Quick",
            "ingredients": [{"name": "Lettuce", "quantity": "1", "unit": "head"}],
            "steps": [{"index": 1, "text": "Mix"}],
        },
    )

    response = client.get("/recipes", params={"max_time": 20, "servings": 2})
    assert response.status_code == 200
    assert len(response.json()) == 0


def test_combined_filters_match_all_conditions(client):
    client.post(
        "/recipes",
        json={
            "name": "Tomato Pasta",
            "description": "Fast dinner",
            "ingredients": [{"name": "Tomato", "quantity": "3", "unit": "pcs"}],
            "steps": [{"index": 1, "text": "Cook"}],
        },
    )

    response = client.get("/recipes", params={"name": "pasta", "ingredient": "tomato"})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Tomato Pasta"


def test_no_results_for_unknown_filters(client):
    response = client.get("/recipes", params={"name": "does-not-exist"})
    assert response.status_code == 200
    assert response.json() == []


def test_invalid_difficulty_returns_422(client):
    response = client.get("/recipes", params={"difficulty": "unknown"})
    assert response.status_code == 422


def test_invalid_time_returns_422(client):
    response = client.get("/recipes", params={"max_time": -1})
    assert response.status_code == 422


def test_backward_compatibility_with_old_recipe_payload(tmp_path):
    storage_path = tmp_path / "recipes.json"
    repo = RecipeRepository(str(storage_path))
    with storage_path.open("w", encoding="utf-8") as handle:
        handle.write(
            '[{"id":"legacy-1","name":"Legacy Recipe","description":"Old format","ingredients":[],"steps":[],"created_at":null,"updated_at":null}]'
        )

    service = RecipeService(repo)
    recipes = service.list_recipes()

    assert len(recipes) == 1
    assert recipes[0].name == "Legacy Recipe"
