"""
Domain events.
"""

from dataclasses import dataclass

from app.events.base import BaseEvent


@dataclass(slots=True)
class RecipeSelectedEvent(BaseEvent):
    recipe_id: str


@dataclass(slots=True)
class CookingStartedEvent(BaseEvent):
    recipe_id: str


@dataclass(slots=True)
class StepChangedEvent(BaseEvent):
    recipe_id: str
    step_index: int


@dataclass(slots=True)
class VoiceCommandEvent(BaseEvent):
    command: str