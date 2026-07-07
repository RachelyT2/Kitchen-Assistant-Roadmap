from fastapi.testclient import TestClient

from app.services.cooking_service import CookingService
from app.services.session_manager import SessionManager
from app.events.bus import EventBus
from main import app
import json
import tempfile
from pathlib import Path


def test_get_state_returns_safe_default_when_no_session(tmp_path):
    service = CookingService(EventBus(), SessionManager(storage_path=str(tmp_path / "sessions.json")))

    state = service.get_state()

    assert state == {
        "active": False,
        "current_step": 0,
        "total_steps": 0,
        "recipe_name": None,
    }


def test_voice_endpoint_returns_json_for_unknown_command():
    client = TestClient(app)

    response = client.post("/voice", params={"command": "totally_unknown"})

    assert response.status_code == 200
    body = response.json()
    assert body["status"] in {"ok", "error"}
    assert isinstance(body["message"], str)
    assert isinstance(body["data"], dict)


def test_voice_endpoint_returns_safe_response_for_current_step_without_recipe():
    client = TestClient(app)

    response = client.post("/voice", params={"command": "what is current step"})

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["message"]
    assert body["data"]


def test_multiple_sessions_do_not_interfere():
    manager = SessionManager()
    first = manager.get_or_create_session("session-a")
    second = manager.get_or_create_session("session-b")

    assert first["session_id"] == "session-a"
    assert second["session_id"] == "session-b"
    assert first["active"] is False
    assert second["active"] is False

    first_state = manager.get_state("session-a")
    second_state = manager.get_state("session-b")

    assert first_state["session_id"] == "session-a"
    assert second_state["session_id"] == "session-b"


def test_session_manager_persists_and_restores_sessions(tmp_path):
    file_path = tmp_path / "sessions.json"
    manager = SessionManager(storage_path=str(file_path))

    manager.update_state("session-a", {"active": True, "current_step": 2, "total_steps": 5, "recipe_id": "r1", "recipe_name": "Soup"})
    manager.update_state("session-b", {"active": False, "current_step": 1, "total_steps": 3, "recipe_id": "r2", "recipe_name": "Salad"})

    reloaded = SessionManager(storage_path=str(file_path))

    state_a = reloaded.get_state("session-a")
    state_b = reloaded.get_state("session-b")

    assert state_a["active"] is True
    assert state_a["current_step"] == 2
    assert state_b["recipe_name"] == "Salad"


def test_corrupt_session_file_is_ignored(tmp_path):
    file_path = tmp_path / "sessions.json"
    file_path.write_text("{not valid json", encoding="utf-8")

    manager = SessionManager(storage_path=str(file_path))
    state = manager.get_state("session-x")

    assert state["active"] is False
    assert state["session_id"] == "session-x"
