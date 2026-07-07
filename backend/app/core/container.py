from app.events.bus import EventBus
from app.events.events import VoiceCommandEvent
from app.events.subscribers import AnalyticsSubscriber, RecipeAuditSubscriber, RecipeLoggerSubscriber
from app.services.cooking_service import CookingService
from app.services.voice_service import VoiceService
from app.services.session_manager import SessionManager
from app.services.recipe_service import RecipeService

from app.repositories.recipe_repository import RecipeRepository
from app.core.seed import seed_recipes

from app.voice.intent import IntentType
from app.events.events import VoiceCommandEvent, RecipeCreatedEvent, RecipeUpdatedEvent, RecipeDeletedEvent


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
        self.session_manager = SessionManager()
        self.cooking_service = CookingService(self.event_bus, self.session_manager)
        self.voice_service = VoiceService(self.event_bus)
        self.recipe_service = RecipeService(self.recipe_repo, self.event_bus)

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

        logger_subscriber = RecipeLoggerSubscriber()
        audit_subscriber = RecipeAuditSubscriber()
        analytics_subscriber = AnalyticsSubscriber()

        self.event_bus.subscribe(RecipeCreatedEvent, logger_subscriber)
        self.event_bus.subscribe(RecipeCreatedEvent, audit_subscriber)
        self.event_bus.subscribe(RecipeCreatedEvent, analytics_subscriber)
        self.event_bus.subscribe(RecipeUpdatedEvent, logger_subscriber)
        self.event_bus.subscribe(RecipeUpdatedEvent, audit_subscriber)
        self.event_bus.subscribe(RecipeUpdatedEvent, analytics_subscriber)
        self.event_bus.subscribe(RecipeDeletedEvent, logger_subscriber)
        self.event_bus.subscribe(RecipeDeletedEvent, audit_subscriber)
        self.event_bus.subscribe(RecipeDeletedEvent, analytics_subscriber)


# Global container instance
container = Container()