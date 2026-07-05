from app.events import EventBus
from app.events.events import RecipeSelectedEvent


def test_publish_event():
    bus = EventBus()

    called = False

    def handler(event):
        nonlocal called
        called = True
        assert event.recipe_id == "cake"

    bus.subscribe(RecipeSelectedEvent, handler)

    bus.publish(
        RecipeSelectedEvent(recipe_id="cake")
    )

    assert called