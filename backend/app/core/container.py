from app.events.bus import EventBus
from app.events.events import VoiceCommandEvent

from app.services.cooking_service import CookingService
from app.services.voice_service import VoiceService

from app.repositories.recipe_repository import RecipeRepository
from app.core.seed import seed_recipes

from app.voice.intent import IntentType
from app.events.events import VoiceCommandEvent


class Container:
    """
    Simple dependency container (MVP version).
    Holds shared singletons for the application.
    """

    def __init__(self):
        # Event system
        self.event_bus = EventBus()

        # Repositories
        self.recipe_repo = RecipeRepository()
        seed_recipes(self.recipe_repo)

        # Services
        self.cooking_service = CookingService(self.event_bus)
        self.voice_service = VoiceService(self.event_bus)

        # Register event handlers
        self._register_handlers()

    def _register_handlers(self):
        """
        Connect events to application logic.
        """

        def handle_voice(event: VoiceCommandEvent):
            cmd = event.command

            if cmd == IntentType.NEXT_STEP.value:
                self.cooking_service.next_step()

            elif cmd == IntentType.REPEAT_STEP.value:
                self.cooking_service.repeat_step()

            elif cmd == IntentType.PREVIOUS_STEP.value:
                self.cooking_service.previous_step()

            elif cmd == IntentType.CURRENT_STEP.value:
                return  

        self.event_bus.subscribe(VoiceCommandEvent, handle_voice)


# Global container instance
container = Container()