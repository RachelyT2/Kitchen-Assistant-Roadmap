from app.events.bus import EventBus
from app.events.events import VoiceCommandEvent
from app.voice.parser import IntentParser
from app.voice.intent import IntentType

from app.voice.response_builder import VoiceResponseBuilder
from app.voice.memory import ConversationMemory

class VoiceService:

    def __init__(self, event_bus: EventBus):
        self._event_bus = event_bus
        self._parser = IntentParser()
        self._builder = VoiceResponseBuilder()
        self._memory = ConversationMemory()

    def handle_command(self, command: str, service=None, session_id: str | None = None):
        try:
            command_text = (command or "").strip()
            intent = self._parser.parse(command_text)

            self._memory.last_command = command_text
            self._memory.last_intent = intent.value

            state = {}
            if service and hasattr(service, "get_state"):
                try:
                    state = service.get_state(session_id) or {}
                    if isinstance(state, dict):
                        self._memory.last_step_index = state.get("current_step", 0)
                        self._memory.recipe_id = state.get("recipe_id")
                except Exception:
                    state = {}

            if intent == IntentType.CURRENT_STEP:
                return self._builder.build(intent, service=service, session_id=session_id)

            try:
                self._event_bus.publish(
                    VoiceCommandEvent(command=intent.value)
                )
            except Exception:
                pass

            return self._builder.build(intent, service=service, session_id=session_id)
        except Exception:
            return self._builder.build(IntentType.UNKNOWN, service=service, session_id=session_id)