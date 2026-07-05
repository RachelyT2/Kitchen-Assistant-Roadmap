# Kitchen Assistant

> Project Structure Specification

---

| Field | Value |
|--------|-------|
| Document | Project Structure |
| Version | 1.0 |
| Status | Approved |
| Owner | Architecture Team |
| Last Updated | July 2026 |

---

# 1. Purpose

This document defines the official repository structure for the Kitchen Assistant project.

It specifies where every source file belongs, how modules are organized, and the architectural boundaries between them.

Unless explicitly approved, this structure must remain stable throughout the lifetime of the project.

---

# 2. Design Goals

The repository structure must satisfy the following goals:

- Easy to understand
- Modular
- Scalable
- Testable
- Offline-first
- Team-friendly
- Suitable for future microservice extraction
- Compatible with CI/CD pipelines

---

# 3. Repository Layout

KitchenAssistant/
│
├── docs/
│
├── backend/
│
├── frontend/
│
├── mobile/
│
├── firmware/
│
├── hardware/
│
├── infrastructure/
│
├── scripts/
│
└── tools/

---

# 4. Documentation

docs/

Contains all project documentation.

Subfolders:

Product/
Architecture/
Research/
Meetings/
ADR/

---

# 5. Backend

backend/

Contains the complete backend application.

Structure:

backend/
│
├── app/
│
├── tests/
│
├── migrations/
│
├── scripts/
│
├── requirements.txt
│
├── pyproject.toml
│
├── README.md
│
└── main.py

---

# 6. Backend/Application Structure

backend/app/

Contains the business logic.

Modules:

api/
core/
models/
repositories/
services/
events/
database/
voice/
ai/
sync/
utils/

---

# 7. Module Responsibilities

api/
REST endpoints.

---

core/
Shared infrastructure.

Examples:

- EventBus
- Configuration
- Logging
- Exceptions

---

models/
Business entities.

Examples:

Recipe
Ingredient
Step
CookingSession

---

repositories/

Responsible only for persistence.

No business logic allowed.

---

services/

Business logic.

Examples:

CookingService

RecipeService

TimerService

VoiceService

---

events/

Application events.

Examples:

RecipeSelected

StepChanged

TimerFinished

VoiceCommandReceived

---

database/

Database configuration.

Migrations.

ORM.

Repositories helpers.

---

voice/

Speech-to-text.

Text-to-speech.

Wake-word.

Intent recognition.

---

ai/

Future AI integrations.

Recipe recommendations.

Ingredient substitutions.

Natural language processing.

---

sync/

Offline synchronization.

Cloud communication.

Conflict resolution.

---

utils/

Pure helper functions.

No business logic.

---

# 8. Frontend

frontend/

Contains the touchscreen application.

Modules:

components/

screens/

hooks/

services/

state/

assets/

---

# 9. Mobile

Future companion application.

---

# 10. Firmware

Embedded hardware software.

---

# 11. Hardware

Electrical documentation.

PCB.

CAD.

Mechanical files.

---

# 12. Infrastructure

Docker.

CI/CD.

Deployment.

Monitoring.

---

# 13. Scripts

Utility scripts.

Database initialization.

Build.

Development.

---

# 14. Tools

Developer utilities.

Generators.

Migration tools.

---

# 15. Naming Conventions

Directories:

snake_case

Python files:

snake_case.py

Classes:

PascalCase

Functions:

snake_case()

Constants:

UPPER_CASE

Private methods:

_prefix()

---

# 16. Architectural Rules

The following dependencies are allowed:

API

↓

Services

↓

Repositories

↓

Database

Services may publish events.

Repositories never publish events.

UI never accesses repositories directly.

Business logic belongs only in services.

No circular dependencies are allowed.

---

# 17. Definition of Done

A feature is considered complete only if:

- Code implemented
- Unit tests pass
- Documentation updated
- Logging added
- Error handling implemented
- API documented