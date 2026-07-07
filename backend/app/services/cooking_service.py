from app.models.recipe import Recipe
from app.models.session import CookingSession
from app.events.bus import EventBus
from app.events.events import (
    CookingStartedEvent,
    StepChangedEvent,
)
from app.services.session_manager import SessionManager


class CookingService:

    def __init__(self, event_bus: EventBus, session_manager: SessionManager | None = None):
        self._event_bus = event_bus
        self._session: CookingSession | None = None
        self._recipe: Recipe | None = None
        self._session_manager = session_manager or SessionManager()

    def start_session(self, recipe: Recipe, session_id: str | None = None) -> CookingSession:
        try:
            self._recipe = recipe
            self._session = CookingSession(recipe_id=recipe.id)
            self._session_manager.update_state(
                session_id,
                {
                    "active": True,
                    "current_step": self._session.current_step,
                    "total_steps": len(recipe.steps) if recipe.steps else 0,
                    "recipe_name": recipe.name,
                    "recipe_id": recipe.id,
                },
            )

            self._event_bus.publish(
                CookingStartedEvent(recipe_id=recipe.id)
            )

            return self._session
        except Exception:
            return self._session or CookingSession(recipe_id="")

    def get_current_step(self):
        if not self._session or not self._recipe or not self._recipe.steps:
            return None

        step_count = len(self._recipe.steps)
        current_step = min(max(self._session.current_step, 0), step_count - 1)

        return self._recipe.steps[current_step]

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
    
    def get_state(self, session_id: str | None = None):
        try:
            session_state = self._session_manager.get_state(session_id)
            if session_state.get("active"):
                return {
                    "active": True,
                    "current_step": session_state.get("current_step", 0),
                    "total_steps": session_state.get("total_steps", 0),
                    "recipe_name": session_state.get("recipe_name"),
                }
        except Exception:
            pass

        if not self._session or not self._recipe:
            return {
                "active": False,
                "current_step": 0,
                "total_steps": 0,
                "recipe_name": None,
            }

        step_count = len(self._recipe.steps) if self._recipe.steps else 0
        current_step = min(max(self._session.current_step, 0), step_count - 1) if step_count > 0 else 0

        return {
            "active": self._session.is_active,
            "current_step": current_step,
            "total_steps": step_count,
            "recipe_name": self._recipe.name,
        }


    def get_progress_text(self, session_id: str | None = None):
        if not self._session or not self._recipe:
            return "No active cooking session"

        step = self.get_current_step()

        return {
            "current_step_text": step.text if step else None,
            "step_number": self._session.current_step + 1,
            "total_steps": len(self._recipe.steps),
        }