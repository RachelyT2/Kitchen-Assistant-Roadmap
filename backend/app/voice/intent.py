from enum import Enum


class IntentType(str, Enum):
    NEXT_STEP = "NEXT_STEP"
    PREVIOUS_STEP = "PREVIOUS_STEP"
    REPEAT_STEP = "REPEAT_STEP"
    CURRENT_STEP = "CURRENT_STEP"
    UNKNOWN = "UNKNOWN"