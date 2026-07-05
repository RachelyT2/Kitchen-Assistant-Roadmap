from dataclasses import dataclass, field


@dataclass
class ConversationMemory:
    last_intent: str | None = None
    last_command: str | None = None
    last_step_index: int | None = None
    recipe_id: str | None = None