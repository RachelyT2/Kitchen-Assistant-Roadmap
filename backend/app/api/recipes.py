from fastapi import APIRouter, HTTPException, Request, status

from app.core.container import container
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeSearchFilters
from app.schemas.recipe_schema import RecipeCreateInput, RecipeUpdateInput
from app.services.recipe_service import RecipePersistenceError

router = APIRouter()


def _serialize_recipe(recipe: Recipe) -> dict:
    return {
        "id": recipe.id,
        "name": recipe.name,
        "description": getattr(recipe, "description", None),
        "ingredients": [
            {
                "name": ingredient.name,
                "quantity": ingredient.quantity,
                "unit": ingredient.unit,
            }
            for ingredient in getattr(recipe, "ingredients", [])
        ],
        "steps": [
            {
                "index": step.index,
                "text": step.text,
                "duration_seconds": step.duration_seconds,
            }
            for step in recipe.steps
        ],
        "category": getattr(recipe, "category", ""),
        "difficulty": getattr(recipe, "difficulty", ""),
        "estimated_time": getattr(recipe, "estimated_time", None),
        "servings": getattr(recipe, "servings", None),
        "tags": getattr(recipe, "tags", []),
        "created_at": getattr(recipe, "created_at", None),
        "updated_at": getattr(recipe, "updated_at", None),
    }


def _parse_search_filters(request: Request) -> RecipeSearchFilters:
    params = request.query_params
    raw_name = params.get("name")
    raw_category = params.get("category")
    raw_difficulty = params.get("difficulty")
    raw_max_time = params.get("max_time")
    raw_min_time = params.get("min_time")
    raw_servings = params.get("servings")
    raw_tags = params.get("tags")
    raw_ingredient = params.get("ingredient")

    if raw_max_time is not None:
        try:
            max_time = int(raw_max_time)
        except ValueError as exc:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="max_time must be an integer") from exc
        if max_time < 0:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="max_time cannot be negative")
    else:
        max_time = None

    if raw_min_time is not None:
        try:
            min_time = int(raw_min_time)
        except ValueError as exc:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="min_time must be an integer") from exc
        if min_time < 0:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="min_time cannot be negative")
    else:
        min_time = None

    if raw_servings is not None:
        try:
            servings = int(raw_servings)
        except ValueError as exc:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="servings must be an integer") from exc
        if servings <= 0:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="servings must be positive")
    else:
        servings = None

    if raw_difficulty is not None and raw_difficulty.lower() not in {"easy", "medium", "hard"}:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="difficulty must be one of: easy, medium, hard")

    tags = tuple(tag.strip() for tag in raw_tags.split(",") if tag.strip()) if raw_tags else ()

    return RecipeSearchFilters(
        name=raw_name,
        category=raw_category,
        difficulty=raw_difficulty,
        max_time=max_time,
        min_time=min_time,
        servings=servings,
        tags=tags,
        ingredient=raw_ingredient,
    )


@router.get("/recipes", response_model=list[dict])
def list_recipes(request: Request):
    filters = _parse_search_filters(request)
    recipes = container.recipe_service.list_recipes(filters)
    return [_serialize_recipe(recipe) for recipe in recipes]


@router.get("/recipes/{recipe_id}", response_model=dict)
def get_recipe(recipe_id: str):
    recipe = container.recipe_service.get_recipe(recipe_id)
    if recipe is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    return _serialize_recipe(recipe)


@router.post("/recipes", status_code=status.HTTP_201_CREATED, response_model=dict)
def create_recipe(payload: RecipeCreateInput):
    recipe = Recipe(
        id="",
        name=payload.name,
        description=payload.description or "",
        ingredients=[Ingredient(**item.model_dump()) for item in payload.ingredients],
        steps=[Step(**item.model_dump()) for item in payload.steps],
        category=payload.category or "",
        difficulty=payload.difficulty or "",
        estimated_time=payload.estimated_time,
        servings=payload.servings,
        tags=list(payload.tags or []),
    )

    try:
        created = container.recipe_service.create_recipe(recipe)
    except RecipePersistenceError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    return _serialize_recipe(created)


@router.put("/recipes/{recipe_id}", response_model=dict)
def update_recipe(recipe_id: str, payload: RecipeUpdateInput):
    data = payload.model_dump(exclude_unset=True)
    try:
        updated = container.recipe_service.update_recipe(recipe_id, data)
    except RecipePersistenceError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    return _serialize_recipe(updated)


@router.delete("/recipes/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(recipe_id: str):
    deleted = container.recipe_service.delete_recipe(recipe_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")


@router.post("/recipes/{recipe_id}/start")
def start_recipe(recipe_id: str):
    recipe = container.recipe_service.get_recipe(recipe_id)
    if recipe is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")

    session = container.cooking_service.start_session(recipe)
    return {
        "message": "Cooking started",
        "session": session,
        "current_step": container.cooking_service.get_current_step(),
    }