from app.voice.intent import IntentType


class IntentParser:

    def parse(self, text: str) -> IntentType:
        t = text.strip().lower()

        # NEXT STEP
        if any(word in t for word in ["הבא", "next", "תעבור", "תמשיך", "שלב הבא"]):
            return IntentType.NEXT_STEP

        # PREVIOUS STEP
        if any(word in t for word in ["חזור", "back", "אחורה", "previous"]):
            return IntentType.PREVIOUS_STEP

        # REPEAT
        if any(word in t for word in ["שוב", "repeat", "תחזור", "again"]):
            return IntentType.REPEAT_STEP

        # CURRENT STEP
        if any(word in t for word in ["מה השלב", "מה עכשיו", "current", "איפה אני"]):
            return IntentType.CURRENT_STEP

        return IntentType.UNKNOWN