from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import uuid4


@dataclass(slots=True)
class BaseEvent:
    """
    Base class for all domain events.
    """

    event_id: str = field(
        default_factory=lambda: str(uuid4()),
        init=False,
    )

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC),
        init=False,
    )

    @property
    def event_name(self) -> str:
        return self.__class__.__name__