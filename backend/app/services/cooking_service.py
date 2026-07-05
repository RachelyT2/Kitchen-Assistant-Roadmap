from app.models.recipe import Recipe
from app.models.session import CookingSession
from app.events.bus import EventBus
from app.events.events import (
    CookingStartedEvent,
    StepChangedEvent,
)


class CookingService:

    def __init__(self, event_bus: EventBus):
        self._event_bus = event_bus
        self._session: CookingSession | None = None
        self._recipe: Recipe | None = None

    def start_session(self, recipe: Recipe) -> CookingSession:
        self._recipe = recipe
        self._session = CookingSession(recipe_id=recipe.id)

        self._event_bus.publish(
            CookingStartedEvent(recipe_id=recipe.id)
        )

        return self._session

    def get_current_step(self):
        if not self._session or not self._recipe:
            return None

        return self._recipe.steps[self._session.current_step]

    def next_step(self):
        if not self._session or not self._recipe:
            return None

        if self._session.current_step < len(self._recipe.steps) - 1:
            self._session.current_step += 1

        step = self.get_current_step()

        self._event_bus.publish(
            StepChangedEvent(
                recipe_id=self._recipe.id,
                step_index=self._session.current_step,
            )
        )

        return step

    def reset(self):
        self._session = None
        self._recipe = None

    def repeat_step(self):
        return self.get_current_step()

    def previous_step(self):
        if not self._session or not self._recipe:
            return None

        if self._session.current_step > 0:
            self._session.current_step -= 1

        return self.get_current_step()
    
    def get_state(self):
        if not self._session or not self._recipe:
            return None

        return {
            "recipe_id": self._recipe.id,
            "recipe_name": self._recipe.name,
            "current_step": self._session.current_step,
            "total_steps": len(self._recipe.steps),
            "is_active": self._session.is_active,
        }


    def get_progress_text(self):
        if not self._session or not self._recipe:
            return "No active cooking session"

        step = self.get_current_step()

        return {
            "current_step_text": step.text if step else None,
            "step_number": self._session.current_step + 1,
            "total_steps": len(self._recipe.steps),
        }