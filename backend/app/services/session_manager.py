from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
import threading
from pathlib import Path
from typing import Any

from app.models.recipe import Recipe


@dataclass(slots=True)
class SessionRecord:
    session_id: str
    active: bool = False
    current_step: int = 0
    total_steps: int = 0
    recipe_name: str | None = None
    recipe_id: str | None = None
    recipe: Recipe | None = None
    updated_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class SessionManager:
    """Minimal in-memory session store for multiple cooking sessions."""

    def __init__(self, storage_path: str | None = None) -> None:
        self._sessions: dict[str, SessionRecord] = {}
        self.default_session_id = "default"
        self._lock = threading.RLock()
        self._storage_path = Path(storage_path or "data/sessions.json")
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        self._loaded = False

    def get_or_create_session(self, session_id: str | None = None) -> dict[str, Any]:
        try:
            self._ensure_loaded()
            safe_id = session_id or self.default_session_id
            with self._lock:
                session = self.get_record(safe_id)
                session.updated_at = datetime.now(timezone.utc).isoformat()
                self._save_to_disk()
                return self._serialize(session)
        except Exception:
            return self._empty_session(self.default_session_id)

    def get_record(self, session_id: str | None = None) -> SessionRecord:
        safe_id = session_id or self.default_session_id
        session = self._sessions.get(safe_id)
        if session is None:
            session = SessionRecord(session_id=safe_id)
            self._sessions[safe_id] = session
        return session

    def get_state(self, session_id: str | None = None) -> dict[str, Any]:
        try:
            self._ensure_loaded()
            safe_id = session_id or self.default_session_id
            with self._lock:
                session = self._sessions.get(safe_id)
                if session is None:
                    return self._empty_session(safe_id)
                return self._serialize(session)
        except Exception:
            return self._empty_session(session_id or self.default_session_id)

    def update_state(self, session_id: str | None = None, data: dict[str, Any] | None = None) -> dict[str, Any]:
        try:
            self._ensure_loaded()
            safe_id = session_id or self.default_session_id
            with self._lock:
                session = self.get_record(safe_id)

                payload = data or {}
                if "active" in payload:
                    session.active = bool(payload["active"])
                if "current_step" in payload:
                    session.current_step = int(payload["current_step"])
                if "total_steps" in payload:
                    session.total_steps = int(payload["total_steps"])
                if "recipe_name" in payload:
                    session.recipe_name = payload["recipe_name"]
                if "recipe_id" in payload:
                    session.recipe_id = payload["recipe_id"]
                if "recipe" in payload:
                    session.recipe = payload["recipe"]
                session.updated_at = datetime.now(timezone.utc).isoformat()
                self._save_to_disk()
                return self._serialize(session)
        except Exception:
            return self._empty_session(session_id or self.default_session_id)

    def reset_session(self, session_id: str | None = None) -> dict[str, Any]:
        try:
            self._ensure_loaded()
            safe_id = session_id or self.default_session_id
            with self._lock:
                self._sessions[safe_id] = SessionRecord(session_id=safe_id)
                self._save_to_disk()
                return self.get_state(safe_id)
        except Exception:
            return self._empty_session(session_id or self.default_session_id)

    def load_from_disk(self) -> None:
        try:
            with self._lock:
                self._load_from_disk()
                self._loaded = True
        except Exception:
            self._loaded = True
            self._sessions = {}

    def save_to_disk(self) -> None:
        try:
            with self._lock:
                self._save_to_disk()
        except Exception:
            return

    def _ensure_loaded(self) -> None:
        if not self._loaded:
            self.load_from_disk()

    def _load_from_disk(self) -> None:
        try:
            if not self._storage_path.exists():
                return

            with self._storage_path.open("r", encoding="utf-8") as fh:
                raw = json.load(fh)

            if not isinstance(raw, dict):
                return

            self._sessions = {}
            for session_id, payload in raw.items():
                if not isinstance(payload, dict):
                    continue
                session = self._deserialize_session(payload, session_id)
                self._sessions[session_id] = session
        except Exception:
            self._sessions = {}

    def _save_to_disk(self) -> None:
        try:
            payload = {}
            for session_id, session in self._sessions.items():
                payload[session_id] = self._serialize(session)

            with self._storage_path.open("w", encoding="utf-8") as fh:
                json.dump(payload, fh, ensure_ascii=False, indent=2)
        except Exception:
            return

    def _serialize_session(self, session: SessionRecord) -> dict[str, Any]:
        return {
            "session_id": session.session_id,
            "active": session.active,
            "current_step": session.current_step,
            "total_steps": session.total_steps,
            "recipe_name": session.recipe_name,
            "recipe_id": session.recipe_id,
            "updated_at": session.updated_at,
        }

    def _serialize(self, session: SessionRecord) -> dict[str, Any]:
        return self._serialize_session(session)

    def _deserialize_session(self, payload: dict[str, Any], session_id: str) -> SessionRecord:
        session = SessionRecord(session_id=session_id)
        session.active = bool(payload.get("active", False))
        session.current_step = int(payload.get("current_step", 0))
        session.total_steps = int(payload.get("total_steps", 0))
        session.recipe_name = payload.get("recipe_name")
        session.recipe_id = payload.get("recipe_id")
        session.updated_at = payload.get("updated_at", datetime.now(timezone.utc).isoformat())
        return session

    def _empty_session(self, session_id: str) -> dict[str, Any]:
        return {
            "session_id": session_id or self.default_session_id,
            "active": False,
            "current_step": 0,
            "total_steps": 0,
            "recipe_name": None,
            "recipe_id": None,
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }
