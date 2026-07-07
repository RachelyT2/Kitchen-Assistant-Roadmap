from __future__ import annotations

import json
import threading
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step


@dataclass(frozen=True)
class RecipeSearchFilters:
    """Search filters for recipe queries."""

    name: str | None = None
    category: str | None = None
    difficulty: str | None = None
    max_time: int | None = None
    min_time: int | None = None
    servings: int | None = None
    tags: tuple[str, ...] = ()
    ingredient: str | None = None

    def has_filters(self) -> bool:
        return any(
            [
                self.name is not None,
                self.category is not None,
                self.difficulty is not None,
                self.max_time is not None,
                self.min_time is not None,
                self.servings is not None,
                bool(self.tags),
                self.ingredient is not None,
            ]
        )


class RecipeRepository:
    """Persist and retrieve recipes from JSON storage."""

    def __init__(self, storage_path: str | Path | None = None) -> None:
        self._storage_path = Path(storage_path or "data/recipes.json")
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._recipes: dict[str, Recipe] = {}
        self._loaded = False
        self._load()

    def list(self) -> list[Recipe]:
        with self._lock:
            self._load()
            return list(self._recipes.values())

    def filter(self, filters: RecipeSearchFilters | None = None) -> list[Recipe]:
        with self._lock:
            self._load()
            recipes = list(self._recipes.values())
            if filters is None or not filters.has_filters():
                return recipes

            return [
                recipe
                for recipe in recipes
                if self._matches_all_filters(recipe, filters)
            ]

    def get(self, recipe_id: str) -> Recipe | None:
        with self._lock:
            self._load()
            return self._recipes.get(recipe_id)

    def create(self, recipe: Recipe) -> Recipe:
        with self._lock:
            if not self._loaded:
                self._load()
            self._recipes[recipe.id] = recipe
            self._save()
            return recipe

    def update(self, recipe: Recipe) -> Recipe:
        with self._lock:
            if not self._loaded:
                self._load()
            self._recipes[recipe.id] = recipe
            self._save()
            return recipe

    def delete(self, recipe_id: str) -> bool:
        with self._lock:
            if not self._loaded:
                self._load()
            if recipe_id not in self._recipes:
                return False
            del self._recipes[recipe_id]
            self._save()
            return True

    def exists(self, recipe_id: str) -> bool:
        with self._lock:
            self._load()
            return recipe_id in self._recipes

    def add(self, recipe: Recipe) -> Recipe:
        return self.create(recipe)

    def _load(self) -> None:
        try:
            if not self._storage_path.exists():
                self._recipes = {}
                self._loaded = True
                return
            with self._storage_path.open("r", encoding="utf-8") as handle:
                raw = json.load(handle)
            if not isinstance(raw, list):
                self._recipes = {}
                self._loaded = True
                return

            loaded_recipes: dict[str, Recipe] = {}
            for item in raw:
                if not isinstance(item, dict):
                    continue
                recipe = self._deserialize_recipe(item)
                loaded_recipes[recipe.id] = recipe

            self._recipes = loaded_recipes
            self._loaded = True
        except Exception:
            self._recipes = {}
            self._loaded = True

    def _save(self) -> None:
        try:
            payload = [self._serialize_recipe(recipe) for recipe in self._recipes.values()]
            with self._storage_path.open("w", encoding="utf-8") as handle:
                json.dump(payload, handle, ensure_ascii=False, indent=2)
        except Exception:
            return

    def _serialize_recipe(self, recipe: Recipe) -> dict[str, Any]:
        return {
            "id": recipe.id,
            "name": recipe.name,
            "description": getattr(recipe, "description", None),
            "ingredients": [
                self._serialize_ingredient(ingredient)
                for ingredient in getattr(recipe, "ingredients", [])
            ],
            "steps": [
                self._serialize_step(step)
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

    def _serialize_ingredient(self, ingredient: Ingredient) -> dict[str, Any]:
        return {
            "name": ingredient.name,
            "quantity": ingredient.quantity,
            "unit": ingredient.unit,
        }

    def _serialize_step(self, step: Step) -> dict[str, Any]:
        return {
            "index": step.index,
            "text": step.text,
            "duration_seconds": step.duration_seconds,
        }

    def _deserialize_recipe(self, payload: dict[str, Any]) -> Recipe:
        return Recipe(
            id=str(payload.get("id") or self._next_id()),
            name=str(payload.get("name", "")),
            description=str(payload.get("description") or ""),
            ingredients=[
                Ingredient(**ingredient)
                for ingredient in payload.get("ingredients", [])
                if isinstance(ingredient, dict)
            ],
            steps=[
                Step(**step)
                for step in payload.get("steps", [])
                if isinstance(step, dict)
            ],
            category=str(payload.get("category") or ""),
            difficulty=str(payload.get("difficulty") or ""),
            estimated_time=payload.get("estimated_time"),
            servings=payload.get("servings"),
            tags=[str(tag) for tag in payload.get("tags", []) if isinstance(tag, str)],
            created_at=payload.get("created_at"),
            updated_at=payload.get("updated_at"),
        )

    def _matches_all_filters(self, recipe: Recipe, filters: RecipeSearchFilters) -> bool:
        if filters.name is not None and filters.name.lower() not in recipe.name.lower():
            return False
        if filters.category is not None:
            if not recipe.category or filters.category.lower() != recipe.category.lower():
                return False
        if filters.difficulty is not None:
            if not recipe.difficulty or filters.difficulty.lower() != recipe.difficulty.lower():
                return False
        if filters.max_time is not None:
            if recipe.estimated_time is None or recipe.estimated_time > filters.max_time:
                return False
        if filters.min_time is not None:
            if recipe.estimated_time is None or recipe.estimated_time < filters.min_time:
                return False
        if filters.servings is not None:
            if recipe.servings is None or recipe.servings != filters.servings:
                return False
        if filters.tags:
            normalized_tags = {tag.lower() for tag in recipe.tags}
            if not any(tag.lower() in normalized_tags for tag in filters.tags):
                return False
        if filters.ingredient is not None:
            ingredient_names = {ingredient.name.lower() for ingredient in recipe.ingredients}
            if filters.ingredient.lower() not in ingredient_names:
                return False
        return True

    def _next_id(self) -> str:
        return str(uuid.uuid4())