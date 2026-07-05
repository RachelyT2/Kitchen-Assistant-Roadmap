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

    def handle_command(self, command: str, service=None):
        intent = self._parser.parse(command)

        self._memory.last_command = command
        self._memory.last_intent = intent.value

        state = None
        if service:
            state = service.get_state()
            if state:
                self._memory.last_step_index = state["current_step"]
                self._memory.recipe_id = state["recipe_id"]

        if intent == IntentType.CURRENT_STEP:
            return self._builder.build(intent, service=service)

        self._event_bus.publish(
            VoiceCommandEvent(command=intent.value)
        )

        return self._builder.build(intent, service=service)