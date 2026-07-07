from fastapi.testclient import TestClient

from app.core.container import container
from app.repositories.recipe_repository import RecipeRepository
from app.services.recipe_service import RecipeService
from main import app


def make_client(tmp_path):
    repo = RecipeRepository(str(tmp_path / "recipes.json"))
    service = RecipeService(repo)
    container.recipe_repo = repo
    container.recipe_service = service
    return TestClient(app)


def test_create_and_list_recipes(tmp_path):
    client = make_client(tmp_path)

    payload = {
        "name": "Pasta",
        "description": "Simple pasta",
        "ingredients": [{"name": "Pasta", "quantity": "200", "unit": "g"}],
        "steps": [{"index": 1, "text": "Boil pasta", "duration_seconds": 600}],
    }

    created = client.post("/recipes", json=payload)
    assert created.status_code == 201

    listed = client.get("/recipes")
    assert listed.status_code == 200
    body = listed.json()
    assert len(body) == 1
    assert body[0]["name"] == "Pasta"


def test_get_recipe(tmp_path):
    client = make_client(tmp_path)
    payload = {
        "name": "Soup",
        "description": "Warm soup",
        "ingredients": [{"name": "Water", "quantity": "1", "unit": "l"}],
        "steps": [{"index": 1, "text": "Boil water"}],
    }
    created = client.post("/recipes", json=payload)
    recipe_id = created.json()["id"]

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Soup"


def test_update_recipe(tmp_path):
    client = make_client(tmp_path)
    created = client.post(
        "/recipes",
        json={
            "name": "Cake",
            "description": "Sweet",
            "ingredients": [{"name": "Flour", "quantity": "1", "unit": "kg"}],
            "steps": [{"index": 1, "text": "Mix"}],
        },
    )
    recipe_id = created.json()["id"]

    updated = client.put(
        f"/recipes/{recipe_id}",
        json={"name": "Cake Updated", "description": "Better"},
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Cake Updated"


def test_delete_recipe(tmp_path):
    client = make_client(tmp_path)
    created = client.post(
        "/recipes",
        json={
            "name": "Toast",
            "description": "Quick",
            "ingredients": [{"name": "Bread", "quantity": "2", "unit": "slices"}],
            "steps": [{"index": 1, "text": "Toast"}],
        },
    )
    recipe_id = created.json()["id"]

    deleted = client.delete(f"/recipes/{recipe_id}")
    assert deleted.status_code == 204

    fetched = client.get(f"/recipes/{recipe_id}")
    assert fetched.status_code == 404


def test_empty_steps_on_update_returns_422(tmp_path):
    client = make_client(tmp_path)
    created = client.post(
        "/recipes",
        json={
            "name": "Toast",
            "description": "Quick",
            "ingredients": [{"name": "Bread", "quantity": "2", "unit": "slices"}],
            "steps": [{"index": 1, "text": "Toast"}],
        },
    )
    recipe_id = created.json()["id"]

    response = client.put(f"/recipes/{recipe_id}", json={"steps": []})
    assert response.status_code == 422


def test_invalid_payload_returns_422(tmp_path):
    client = make_client(tmp_path)
    response = client.post(
        "/recipes",
        json={"name": "", "steps": []},
    )
    assert response.status_code == 422


def test_missing_recipe_returns_404(tmp_path):
    client = make_client(tmp_path)
    response = client.get("/recipes/not-found")
    assert response.status_code == 404
