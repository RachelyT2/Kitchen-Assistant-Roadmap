from app.models.recipe import Recipe
from app.models.step import Step
from app.services.cooking_service import CookingService
from app.events import EventBus
from app.events.events import CookingStartedEvent, StepChangedEvent


def test_cooking_service_events():
    bus = EventBus()

    events = []

    def handler(event):
        events.append(event)

    bus.subscribe(CookingStartedEvent, handler)
    bus.subscribe(StepChangedEvent, handler)

    recipe = Recipe(
        id="1",
        name="Cake",
        steps=[
            Step(index=0, text="Mix ingredients"),
            Step(index=1, text="Bake"),
        ],
    )

    service = CookingService(bus)

    service.start_session(recipe)
    service.next_step()

    assert len(events) == 2
    assert isinstance(events[0], CookingStartedEvent)
    assert isinstance(events[1], StepChangedEvent)