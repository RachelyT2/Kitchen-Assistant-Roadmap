import logging

from app.events.bus import EventBus
from app.events.events import RecipeCreatedEvent, RecipeDeletedEvent, RecipeUpdatedEvent
from app.events.subscribers import AnalyticsSubscriber, RecipeAuditSubscriber, RecipeLoggerSubscriber
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.step import Step
from app.repositories.recipe_repository import RecipeRepository
from app.services.recipe_service import RecipeService


def make_recipe(recipe_id: str = "recipe-1") -> Recipe:
    return Recipe(
        id=recipe_id,
        name="Pasta",
        description="A simple pasta recipe",
        ingredients=[Ingredient(name="Pasta", quantity="1", unit="box")],
        steps=[Step(index=1, text="Cook pasta")],
    )


def test_recipe_service_publishes_created_event(tmp_path):
    repo = RecipeRepository(str(tmp_path / "recipes.json"))
    event_bus = EventBus()
    service = RecipeService(repo, event_bus)

    published_events = []
    event_bus.subscribe(RecipeCreatedEvent, published_events.append)

    created = service.create_recipe(make_recipe())

    assert created.id == "recipe-1"
    assert len(published_events) == 1
    assert isinstance(published_events[0], RecipeCreatedEvent)
    assert published_events[0].recipe.id == created.id


def test_recipe_service_publishes_updated_and_deleted_events(tmp_path):
    repo = RecipeRepository(str(tmp_path / "recipes.json"))
    event_bus = EventBus()
    service = RecipeService(repo, event_bus)

    published_events = []
    event_bus.subscribe(RecipeUpdatedEvent, published_events.append)
    event_bus.subscribe(RecipeDeletedEvent, published_events.append)

    created = service.create_recipe(make_recipe())
    updated = service.update_recipe(created.id, {"name": "Updated Pasta"})
    deleted = service.delete_recipe(created.id)

    assert updated is not None
    assert updated.name == "Updated Pasta"
    assert deleted is True
    assert len(published_events) == 2
    assert isinstance(published_events[0], RecipeUpdatedEvent)
    assert isinstance(published_events[1], RecipeDeletedEvent)


def test_recipe_subscribers_receive_events_and_log(tmp_path, caplog):
    repo = RecipeRepository(str(tmp_path / "recipes.json"))
    event_bus = EventBus()
    service = RecipeService(repo, event_bus)

    logger_subscriber = RecipeLoggerSubscriber()
    audit_subscriber = RecipeAuditSubscriber()
    analytics_subscriber = AnalyticsSubscriber()
    event_bus.subscribe(RecipeCreatedEvent, logger_subscriber)
    event_bus.subscribe(RecipeCreatedEvent, audit_subscriber)
    event_bus.subscribe(RecipeCreatedEvent, analytics_subscriber)

    with caplog.at_level(logging.INFO):
        service.create_recipe(make_recipe())

    assert "Recipe created" in caplog.text
    assert "audit" in caplog.text.lower()
    assert "analytics" in caplog.text.lower()
