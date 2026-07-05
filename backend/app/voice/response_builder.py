from app.voice.intent import IntentType


class VoiceResponseBuilder:
    """
    Converts intents + cooking state into human-readable responses.
    Fully safe against None states and missing sessions.
    """

    def build(self, intent, service=None):
        # -------------------------
        # GUARD: no service
        # -------------------------
        if service is None:
            return {
                "intent": intent.value,
                "message": "Service not available."
            }

        # -------------------------
        # NEXT STEP
        # -------------------------
        if intent == IntentType.NEXT_STEP:
            step = service.get_current_step()

            if not step:
                return {
                    "intent": intent.value,
                    "message": "No active recipe or no next step available."
                }

            return {
                "intent": intent.value,
                "message": f"Moved to next step: {step.text}",
                "step": step
            }

        # -------------------------
        # PREVIOUS STEP
        # -------------------------
        if intent == IntentType.PREVIOUS_STEP:
            step = service.get_current_step()

            if not step:
                return {
                    "intent": intent.value,
                    "message": "No active recipe or previous step available."
                }

            return {
                "intent": intent.value,
                "message": f"Moved back to previous step: {step.text}",
                "step": step
            }

        # -------------------------
        # REPEAT STEP
        # -------------------------
        if intent == IntentType.REPEAT_STEP:
            step = service.get_current_step()

            if not step:
                return {
                    "intent": intent.value,
                    "message": "No active recipe to repeat."
                }

            return {
                "intent": intent.value,
                "message": f"Repeating step: {step.text}",
                "step": step
            }

        # -------------------------
        # CURRENT STEP (STATE AWARE)
        # -------------------------
        if intent == IntentType.CURRENT_STEP:
            state = service.get_state()
            step = service.get_current_step()

            if not state or not step:
                last_cmd = None
                if hasattr(service, "_memory"):
                    last_cmd = service._memory.last_command

                return {
                    "intent": intent.value,
                    "message": "No active recipe. Start a recipe first.",
                    "hint": f"Last command was: {last_cmd}" if last_cmd else None
                }

            return {
                "intent": intent.value,
                "message": (
                    f"You are on step {state['current_step'] + 1} "
                    f"out of {state['total_steps']}: {step.text}"
                ),
                "state": state,
                "step": {
                    "index": state["current_step"],
                    "text": step.text
                },
                "context": {
                    "recipe_id": state.get("recipe_id"),
                    "progress": f"{state['current_step'] + 1}/{state['total_steps']}"
                }
            }

        # -------------------------
        # UNKNOWN INTENT
        # -------------------------
        return {
            "intent": IntentType.UNKNOWN.value,
            "message": "Sorry, I did not understand the command."
        }