from __future__ import annotations

import logging
from typing import Any

from app.events.events import RecipeCreatedEvent, RecipeDeletedEvent, RecipeUpdatedEvent

logger = logging.getLogger(__name__)


class RecipeLoggerSubscriber:
    """Lightweight subscriber that logs recipe lifecycle events."""

    def __call__(self, event: Any) -> None:
        if isinstance(event, RecipeCreatedEvent):
            logger.info("Recipe created: %s", event.recipe.name)
        elif isinstance(event, RecipeUpdatedEvent):
            logger.info("Recipe updated: %s", event.recipe.name)
        elif isinstance(event, RecipeDeletedEvent):
            logger.info("Recipe deleted: %s", event.recipe_id)


class RecipeAuditSubscriber:
    """Placeholder audit subscriber for future integrations."""

    def __call__(self, event: Any) -> None:
        if isinstance(event, RecipeCreatedEvent):
            logger.info("audit: created recipe %s", event.recipe.id)
        elif isinstance(event, RecipeUpdatedEvent):
            logger.info("audit: updated recipe %s", event.recipe.id)
        elif isinstance(event, RecipeDeletedEvent):
            logger.info("audit: deleted recipe %s", event.recipe_id)


class AnalyticsSubscriber:
    """Placeholder analytics subscriber for future integrations."""

    def __call__(self, event: Any) -> None:
        if isinstance(event, RecipeCreatedEvent):
            logger.info("analytics: recipe created %s", event.recipe.id)
        elif isinstance(event, RecipeUpdatedEvent):
            logger.info("analytics: recipe updated %s", event.recipe.id)
        elif isinstance(event, RecipeDeletedEvent):
            logger.info("analytics: recipe deleted %s", event.recipe_id)
