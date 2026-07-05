from fastapi import APIRouter

from app.core.container import container

router = APIRouter()


@router.get("/recipes")
def list_recipes():
    return container.recipe_repo.list()


@router.get("/recipes/{recipe_id}")
def get_recipe(recipe_id: str):
    recipe = container.recipe_repo.get(recipe_id)

    if not recipe:
        return {"error": "Recipe not found"}

    return recipe


@router.post("/recipes/{recipe_id}/start")
def start_recipe(recipe_id: str):
    recipe = container.recipe_repo.get(recipe_id)

    if not recipe:
        return {"error": "Recipe not found"}

    session = container.cooking_service.start_session(recipe)

    return {
        "message": "Cooking started",
        "session": session,
        "current_step": container.cooking_service.get_current_step(),
    }
@router.get("/recipes/{recipe_id}/current")
def current_step(recipe_id: str):
    return container.cooking_service.get_current_step()


@router.post("/recipes/{recipe_id}/next")
def next_step(recipe_id: str):
    return container.cooking_service.next_step()


@router.post("/recipes/{recipe_id}/repeat")
def repeat_step(recipe_id: str):
    return container.cooking_service.repeat_step()


@router.post("/recipes/{recipe_id}/previous")
def previous_step(recipe_id: str):
    return container.cooking_service.previous_step()

@router.get("/recipes/{recipe_id}/state")
def get_state(recipe_id: str):
    state = container.cooking_service.get_state()

    if not state:
        return {"error": "No active session"}

    return state