"""
In-memory Event Bus.

The implementation is intentionally simple but exposes
a stable interface that can later be backed by RabbitMQ,
Kafka or NATS without changing application code.
"""

from collections import defaultdict
from collections.abc import Callable
from typing import Any

from app.events.base import BaseEvent


EventHandler = Callable[[BaseEvent], Any]


class EventBus:

    def __init__(self) -> None:
        self._handlers: dict[type[BaseEvent], list[EventHandler]] = defaultdict(list)

    def subscribe(
        self,
        event_type: type[BaseEvent],
        handler: EventHandler,
    ) -> None:
        self._handlers[event_type].append(handler)

    def publish(self, event: BaseEvent) -> None:
        handlers = self._handlers.get(type(event), [])

        for handler in handlers:
            handler(event)