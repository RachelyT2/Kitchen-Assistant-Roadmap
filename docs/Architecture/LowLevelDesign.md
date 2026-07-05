# Kitchen Assistant

> Low Level Design (LLD)

---

| Field | Value |
|--------|-------|
| Document | Low Level Design |
| Version | 1.0 |
| Status | Draft |
| Owner | Engineering Team |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Core Module Breakdown
3. Cooking Engine Design
4. Voice Engine Design
5. Recipe Engine Design
6. Timer System Design
7. Data Models
8. Class Diagrams (Textual)
9. API Interfaces
10. State Management
11. Error Handling Design

---

# 1. Overview

This document defines the low-level design of Kitchen Assistant.

It translates system architecture into concrete classes, interfaces, and data structures.

---

# 2. Core Module Breakdown

System is divided into:

- CookingEngine
- VoiceEngine
- RecipeEngine
- TimerManager
- StorageManager
- ContextManager

---

# 3. Cooking Engine Design

## Responsibilities:
- Manage cooking sessions
- Track current step
- Handle navigation (next/prev)
- Persist state

## Class Structure:

```python
class CookingEngine:
    def __init__(self, recipe, storage, voice_engine):
        self.recipe = recipe
        self.storage = storage
        self.voice_engine = voice_engine
        self.current_step = 0
        self.session_active = False

    def start_session(self):
        self.session_active = True
        self.current_step = 0
        self._announce_step()

    def next_step(self):
        if self.current_step < len(self.recipe.steps) - 1:
            self.current_step += 1
            self._announce_step()

    def previous_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self._announce_step()

    def pause(self):
        self.session_active = False
        self.storage.save_state(self)

    def resume(self):
        state = self.storage.load_state()
        self.current_step = state.current_step
        self.session_active = True
        self._announce_step()

    def _announce_step(self):
        step = self.recipe.steps[self.current_step]
        self.voice_engine.speak(step.text)
```

---

# 4. Voice Engine Design

## Responsibilities:
- Speech recognition
- Intent parsing
- Voice output

```python
class VoiceEngine:
    def listen(self):
        pass

    def recognize(self, audio):
        pass

    def parse_intent(self, text):
        if "next" in text:
            return "NEXT_STEP"
        if "repeat" in text:
            return "REPEAT_STEP"
        if "pause" in text:
            return "PAUSE"
        return "UNKNOWN"

    def speak(self, text):
        pass
```

---

# 5. Recipe Engine Design

## Responsibilities:
- Load recipes
- Search recipes
- Apply substitutions

```python
class RecipeEngine:
    def __init__(self, database):
        self.db = database

    def get_recipe(self, recipe_id):
        return self.db.load(recipe_id)

    def search(self, query):
        return self.db.search(query)

    def substitute(self, ingredient):
        return self.db.get_substitutes(ingredient)
```

---

# 6. Timer System Design

```python
class Timer:
    def __init__(self, duration, name):
        self.duration = duration
        self.name = name
        self.remaining = duration
        self.active = False

class TimerManager:
    def __init__(self):
        self.timers = []

    def create_timer(self, duration, name):
        timer = Timer(duration, name)
        self.timers.append(timer)
        return timer

    def tick(self):
        for t in self.timers:
            if t.active:
                t.remaining -= 1
                if t.remaining <= 0:
                    self._notify(t)

    def _notify(self, timer):
        print(f"Timer finished: {timer.name}")
```

---

# 7. Data Models

```python
class Recipe:
    def __init__(self, id, name, steps, ingredients):
        self.id = id
        self.name = name
        self.steps = steps
        self.ingredients = ingredients

class Step:
    def __init__(self, text, duration=None):
        self.text = text
        self.duration = duration
```

---

# 8. State Management

Cooking session state:

```python
class SessionState:
    def __init__(self):
        self.recipe_id = None
        self.current_step = 0
        self.timers = []
        self.is_active = False
```

---

# 9. Storage Layer

```python
class StorageManager:
    def save_state(self, engine):
        pass

    def load_state(self):
        pass

    def save_recipe(self, recipe):
        pass
```

---

# 10. Error Handling Design

- Unknown voice command → fallback clarification
- Missing recipe → retry or fallback list
- Timer failure → auto-restart attempt
- State corruption → reset session safely