# Kitchen Assistant

> Event System Design (Pub/Sub)

---

| Field | Value |
|--------|-------|
| Document | Event System Design |
| Version | 1.0 |
| Status | Draft |
| Owner | Engineering Team |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Why Event-Driven Architecture
3. Core Principles
4. Event Bus Design
5. Core Events List
6. Producers and Consumers
7. Event Flow Examples
8. State Consistency Strategy
9. Offline Event Queue
10. Error Handling in Events

---

# 1. Overview

This document defines the event-driven architecture of Kitchen Assistant.

The system uses a **Publish/Subscribe (Pub/Sub)** model to decouple components.

---

# 2. Why Event-Driven Architecture

Kitchen Assistant has many independent subsystems:

- Voice Engine
- Cooking Engine
- Timer System
- UI Layer
- Sync Engine

To avoid tight coupling, all communication happens through events.

---

# 3. Core Principles

- No direct module-to-module dependency
- All state changes emit events
- Events are immutable
- Events are time-ordered
- Consumers do not modify events

---

# 4. Event Bus Design

```python
class EventBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self, event_type, handler):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(handler)

    def publish(self, event):
        handlers = self.subscribers.get(event.type, [])
        for handler in handlers:
            handler(event)
```

---

# 5. Core Events List

## Cooking Events

- `RECIPE_SELECTED`
- `COOKING_STARTED`
- `STEP_CHANGED`
- `COOKING_PAUSED`
- `COOKING_RESUMED`
- `COOKING_COMPLETED`

---

## Voice Events

- `VOICE_INPUT_RECEIVED`
- `INTENT_PARSED`
- `VOICE_COMMAND_EXECUTED`
- `VOICE_ERROR`

---

## Timer Events

- `TIMER_CREATED`
- `TIMER_STARTED`
- `TIMER_TICK`
- `TIMER_FINISHED`

---

## System Events

- `SYSTEM_OFFLINE`
- `SYSTEM_ONLINE`
- `SYNC_STARTED`
- `SYNC_COMPLETED`
- `STATE_SAVED`

---

# 6. Producers and Consumers

## Producers:
- VoiceEngine → voice events
- CookingEngine → cooking events
- TimerManager → timer events
- SyncEngine → system events

## Consumers:
- UI Layer
- Voice Response System
- Logging System
- Storage Manager

---

# 7. Event Flow Examples

## Example 1: User says "next step"

```
VOICE_INPUT_RECEIVED
    ↓
INTENT_PARSED (NEXT_STEP)
    ↓
COOKING_ENGINE handles event
    ↓
STEP_CHANGED
    ↓
UI updates + Voice output
```

---

## Example 2: Timer finishes

```
TIMER_FINISHED
    ↓
VoiceEngine speaks notification
    ↓
UI shows alert
```

---

# 8. State Consistency Strategy

To avoid inconsistent states:

- CookingEngine is single source of truth
- All state updates come from events
- State is persisted after every major event
- Event replay supported for recovery

---

# 9. Offline Event Queue

When offline:

- Events stored locally in queue
- Marked with timestamps
- Replayed when connection returns

```python
class OfflineEventQueue:
    def add(self, event):
        pass

    def replay(self):
        pass
```

---

# 10. Error Handling in Events

- Unknown events are ignored safely
- Failed handlers do not block event bus
- Errors are emitted as `EVENT_ERROR`
- System continues operation even if one module fails
```