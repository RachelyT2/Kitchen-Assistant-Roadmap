from app.voice.intent import IntentType


class VoiceResponseBuilder:
    """
    Converts intents + cooking state into human-readable responses.
    Fully safe against None states and missing sessions.
    """

    def _build_response(self, message, data=None, status="ok", intent=None):
        return {
            "status": status,
            "message": message,
            "data": data or {},
            **({"intent": intent} if intent else {}),
        }

    def build(self, intent, service=None, session_id=None):
        try:
            intent_value = intent.value if hasattr(intent, "value") else str(intent)

            if service is None:
                return self._build_response(
                    "Service not available.",
                    {"intent": intent_value},
                    status="error",
                    intent=intent_value,
                )

            if intent == IntentType.NEXT_STEP:
                step = service.get_current_step() if hasattr(service, "get_current_step") else None

                if not step:
                    return self._build_response(
                        "No active recipe or no next step available.",
                        {"intent": intent_value, "state": service.get_state(session_id) if hasattr(service, "get_state") else {}},
                        intent=intent_value,
                    )

                return self._build_response(
                    f"Moved to next step: {getattr(step, 'text', '')}",
                    {"intent": intent_value, "step": {"text": getattr(step, 'text', None)}},
                    intent=intent_value,
                )

            if intent == IntentType.PREVIOUS_STEP:
                step = service.get_current_step() if hasattr(service, "get_current_step") else None

                if not step:
                    return self._build_response(
                        "No active recipe or previous step available.",
                        {"intent": intent_value, "state": service.get_state(session_id) if hasattr(service, "get_state") else {}},
                        intent=intent_value,
                    )

                return self._build_response(
                    f"Moved back to previous step: {getattr(step, 'text', '')}",
                    {"intent": intent_value, "step": {"text": getattr(step, 'text', None)}},
                    intent=intent_value,
                )

            if intent == IntentType.REPEAT_STEP:
                step = service.get_current_step() if hasattr(service, "get_current_step") else None

                if not step:
                    return self._build_response(
                        "No active recipe to repeat.",
                        {"intent": intent_value, "state": service.get_state(session_id) if hasattr(service, "get_state") else {}},
                        intent=intent_value,
                    )

                return self._build_response(
                    f"Repeating step: {getattr(step, 'text', '')}",
                    {"intent": intent_value, "step": {"text": getattr(step, 'text', None)}},
                    intent=intent_value,
                )

            if intent == IntentType.CURRENT_STEP:
                state = service.get_state(session_id) if hasattr(service, "get_state") else {}
                step = service.get_current_step() if hasattr(service, "get_current_step") else None

                if not isinstance(state, dict):
                    state = {}

                if not state.get("active", False) or not step:
                    last_cmd = None
                    if hasattr(service, "_memory"):
                        last_cmd = getattr(service._memory, "last_command", None)

                    return self._build_response(
                        "No active recipe. Start a recipe first.",
                        {
                            "intent": intent_value,
                            "state": state,
                            "hint": f"Last command was: {last_cmd}" if last_cmd else None,
                        },
                        intent=intent_value,
                    )

                return self._build_response(
                    f"You are on step {state.get('current_step', 0) + 1} out of {state.get('total_steps', 0)}: {getattr(step, 'text', '')}",
                    {
                        "intent": intent_value,
                        "state": state,
                        "step": {
                            "index": state.get("current_step", 0),
                            "text": getattr(step, "text", None),
                        },
                        "context": {
                            "recipe_id": state.get("recipe_id"),
                            "progress": f"{state.get('current_step', 0) + 1}/{state.get('total_steps', 0)}",
                        },
                    },
                    intent=intent_value,
                )

            return self._build_response(
                "Sorry, I did not understand the command.",
                {"intent": intent_value, "state": service.get_state() if hasattr(service, "get_state") else {}},
                intent=intent_value,
            )
        except Exception as exc:
            return self._build_response(
                "Voice command failed.",
                {"error": str(exc)},
                status="error",
            )