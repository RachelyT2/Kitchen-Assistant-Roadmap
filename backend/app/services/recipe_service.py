from __future__ import annotations

import threading
import uuid
from datetime import datetime, timezone
from typing import Any

from app.events.bus import EventBus
from app.events.events import RecipeCreatedEvent, RecipeDeletedEvent, RecipeStartedEvent, RecipeUpdatedEvent
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeRepository, RecipeSearchFilters


class RecipePersistenceError(RuntimeError):
    """Raised when recipe validation or business rules fail."""


class RecipeService:
    """Manage recipe business rules and delegate persistence to a repository."""

    def __init__(self, recipe_repository: RecipeRepository, event_bus: EventBus | None = None) -> None:
        self._repository = recipe_repository
        self._event_bus = event_bus
        self._lock = threading.RLock()

    def create_recipe(self, recipe: Recipe) -> Recipe:
        """Create a new recipe and persist it."""
        self._validate_recipe(recipe)
        with self._lock:
            recipe.id = recipe.id or str(uuid.uuid4())
            recipe.created_at = recipe.created_at or self._now()
            recipe.updated_at = self._now()
            created_recipe = self._repository.create(recipe)
            self._publish_event(RecipeCreatedEvent(created_recipe))
            return created_recipe

    def get_recipe(self, recipe_id: str) -> Recipe | None:
        """Return a recipe by id or None if missing."""
        with self._lock:
            return self._repository.get(recipe_id)

    def list_recipes(self, filters: RecipeSearchFilters | None = None) -> list[Recipe]:
        """Return all persisted recipes or a filtered subset."""
        with self._lock:
            if filters is None:
                return self._repository.list()
            return list(self._repository.filter(filters))

    def update_recipe(self, recipe_id: str, data: dict[str, Any]) -> Recipe | None:
        """Update an existing recipe if present."""
        with self._lock:
            recipe = self._repository.get(recipe_id)
            if recipe is None:
                return None

            updated_recipe = self._apply_updates(recipe, data)
            self._validate_recipe(updated_recipe)
            updated_recipe.updated_at = self._now()
            persisted_recipe = self._repository.update(updated_recipe)
            self._publish_event(RecipeUpdatedEvent(persisted_recipe))
            return persisted_recipe

    def delete_recipe(self, recipe_id: str) -> bool:
        """Delete a recipe by id."""
        with self._lock:
            deleted = self._repository.delete(recipe_id)
            if deleted:
                self._publish_event(RecipeDeletedEvent(recipe_id))
            return deleted

    def _apply_updates(self, recipe: Recipe, data: dict[str, Any]) -> Recipe:
        updated = Recipe(
            id=recipe.id,
            name=recipe.name,
            description=recipe.description,
            ingredients=list(recipe.ingredients),
            steps=list(recipe.steps),
            created_at=recipe.created_at,
            updated_at=recipe.updated_at,
        )

        if "name" in data and data["name"] is not None:
            updated.name = str(data["name"])
        if "description" in data and data["description"] is not None:
            updated.description = str(data["description"])
        if "ingredients" in data and data["ingredients"] is not None:
            updated.ingredients = [Ingredient(**ingredient) for ingredient in data["ingredients"]]
        if "steps" in data and data["steps"] is not None:
            updated.steps = [Step(**step) for step in data["steps"]]

        return updated

    def _validate_recipe(self, recipe: Recipe) -> None:
        if not recipe.name or not recipe.name.strip():
            raise RecipePersistenceError("Recipe name is required")
        if not recipe.steps:
            raise RecipePersistenceError("At least one step is required")
        for step in recipe.steps:
            if not step.text or not step.text.strip():
                raise RecipePersistenceError("Step text is required")
        for ingredient in recipe.ingredients:
            if not ingredient.name or not ingredient.name.strip():
                raise RecipePersistenceError("Ingredient name is required")

    def start_recipe(self, recipe_id: str) -> Recipe | None:
        """Publish a lightweight start event for a recipe if it exists."""
        with self._lock:
            recipe = self._repository.get(recipe_id)
            if recipe is None:
                return None
            self._publish_event(RecipeStartedEvent(recipe))
            return recipe

    def _publish_event(self, event: object) -> None:
        if self._event_bus is not None:
            self._event_bus.publish(event)

    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()
