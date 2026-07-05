# Kitchen Assistant

> Database Design & Data Model

---

| Field | Value |
|--------|-------|
| Document | Database Design |
| Version | 1.0 |
| Status | Draft |
| Owner | Engineering Team |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Design Principles
3. Data Storage Strategy
4. Core Entities
5. Recipes Model
6. Cooking Sessions Model
7. Timers Model
8. Events Storage Model
9. Offline Strategy
10. Sync Strategy
11. Data Consistency Rules

---

# 1. Overview

This document defines the data model and storage architecture for Kitchen Assistant.

It supports both:
- Offline-first operation
- Optional cloud synchronization

---

# 2. Design Principles

- Local-first storage is primary
- Cloud is optional enhancement
- Data must be recoverable after crash
- Schema must support versioning
- Event history is append-only

---

# 3. Data Storage Strategy

## Local Storage (Primary)

- Embedded database (SQLite / IndexedDB equivalent)
- Used for:
  - Recipes
  - Sessions
  - Timers
  - Cached events

---

## Cloud Storage (Optional)

- Backup and sync layer
- Used for:
  - User data (future)
  - Recipe updates
  - Cross-device sync

---

# 4. Core Entities Overview

Main entities:

- Recipe
- Step
- CookingSession
- Timer
- EventLog

---

# 5. Recipes Model

```sql id="r1"
TABLE recipes (
    id TEXT PRIMARY KEY,
    name TEXT,
    difficulty TEXT,
    prep_time INTEGER,
    created_at TIMESTAMP
);
```

---

```sql id="r2"
TABLE recipe_steps (
    id TEXT PRIMARY KEY,
    recipe_id TEXT,
    step_index INTEGER,
    text TEXT,
    duration INTEGER,
    FOREIGN KEY(recipe_id) REFERENCES recipes(id)
);
```

---

```sql id="r3"
TABLE ingredients (
    id TEXT PRIMARY KEY,
    recipe_id TEXT,
    name TEXT,
    amount TEXT
);
```

---

# 6. Cooking Sessions Model

```sql id="r4"
TABLE cooking_sessions (
    id TEXT PRIMARY KEY,
    recipe_id TEXT,
    current_step INTEGER,
    status TEXT, -- ACTIVE | PAUSED | COMPLETED
    started_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

---

# 7. Timers Model

```sql id="r5"
TABLE timers (
    id TEXT PRIMARY KEY,
    session_id TEXT,
    label TEXT,
    duration INTEGER,
    remaining INTEGER,
    status TEXT -- ACTIVE | FINISHED
);
```

---

# 8. Event Storage Model (Append-Only Log)

```sql id="r6"
TABLE event_log (
    id TEXT PRIMARY KEY,
    session_id TEXT,
    event_type TEXT,
    payload JSON,
    timestamp TIMESTAMP
);
```

---

## Purpose of Event Log:

- Debugging
- Recovery after crash
- Sync between devices
- Reconstruct session state

---

# 9. Offline Strategy

- All writes go first to local DB
- Event log stores every action
- No dependency on cloud for core flow
- Periodic background cleanup allowed

---

# 10. Sync Strategy

When online:

1. Push local event log to cloud
2. Merge with remote events
3. Resolve conflicts via timestamp priority
4. Rebuild session state if needed

---

# 11. Data Consistency Rules

- Cooking session is single source of truth
- Event log is immutable (append-only)
- State is derived from events
- No partial writes allowed
- Failed sync does not block local usage
```
