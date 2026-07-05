# Kitchen Assistant

> Use Cases

---

| Field | Value |
|--------|-------|
| Document | Use Cases |
| Version | 1.0 |
| Status | Draft |
| Owner | Product + Engineering |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Use Case Format
3. Core Cooking Use Cases
4. Voice Interaction Use Cases
5. Recipe Management Use Cases
6. Timer Use Cases
7. Offline Use Cases
8. Error Handling Use Cases

---

# 1. Overview

This document defines system-level use cases for Kitchen Assistant.

Each use case describes a complete interaction between the user and the system.

---

# 2. Use Case Format

Each use case includes:

- Actor
- Preconditions
- Main Flow
- Alternative Flows
- Postconditions

---

# 3. Core Cooking Use Cases

---

## UC-001: Start Cooking Session

**Actor:** User

**Preconditions:**
- User has selected a recipe

**Main Flow:**
1. User selects a recipe.
2. System loads recipe details.
3. System asks user to start cooking session.
4. User confirms.
5. System initializes cooking session.
6. System displays first step.

**Postconditions:**
- Cooking session is active
- Step 1 is displayed

---

## UC-002: Navigate Cooking Steps

**Actor:** User

**Preconditions:**
- Cooking session is active

**Main Flow:**
1. User says “next step”.
2. System advances to next step.
3. System displays updated step.
4. System reads step aloud.

**Alternative Flow:**
- If user says “repeat step”, system replays current step.

**Postconditions:**
- Current step updated

---

## UC-003: Resume Interrupted Session

**Actor:** User

**Preconditions:**
- Previous session exists

**Main Flow:**
1. User opens Kitchen Assistant.
2. System detects saved session.
3. System prompts resume.
4. User confirms.
5. System restores last step and timers.

**Postconditions:**
- Cooking session resumed at last state

---

# 4. Voice Interaction Use Cases

---

## UC-010: Voice Command Execution

**Actor:** User

**Preconditions:**
- System is active

**Main Flow:**
1. User speaks a command.
2. System processes speech input.
3. System maps command to action.
4. System executes action.
5. System provides voice feedback.

**Alternative Flow:**
- If command unclear → system asks user to repeat.

---

## UC-011: Ask Cooking Question

**Actor:** User

**Preconditions:**
- Cooking session is active

**Main Flow:**
1. User asks question (“Can I replace butter?”).
2. System detects context.
3. System searches ingredient substitution rules.
4. System responds with suggestion.

---

# 5. Recipe Management Use Cases

---

## UC-020: Search Recipe

**Actor:** User

**Main Flow:**
1. User searches for recipe by name or ingredient.
2. System queries local database.
3. System returns matching recipes.
4. User selects recipe.

---

## UC-021: Save Recipe

**Actor:** User

**Main Flow:**
1. User opens recipe.
2. User selects “Save”.
3. System stores recipe locally.
4. System confirms action.

---

# 6. Timer Use Cases

---

## UC-030: Create Timer

**Actor:** User

**Main Flow:**
1. User says “set timer for 10 minutes”.
2. System creates timer.
3. System starts countdown.
4. System announces completion when finished.

---

## UC-031: Multiple Timers

**Actor:** User

**Main Flow:**
1. User creates multiple timers.
2. System tracks each independently.
3. System announces each completion separately.

---

# 7. Offline Use Cases

---

## UC-040: Offline Cooking

**Actor:** User

**Preconditions:**
- No internet connection

**Main Flow:**
1. User starts cooking session.
2. System loads local recipe.
3. System executes all commands offline.
4. System stores progress locally.

---

## UC-041: Offline Voice Command

**Actor:** User

**Main Flow:**
1. User issues voice command.
2. System uses local speech engine.
3. System executes supported offline action.

---

# 8. Error Handling Use Cases

---

## UC-050: Unrecognized Voice Input

**Actor:** User

**Main Flow:**
1. User speaks unclear command.
2. System fails to map intent.
3. System asks user to repeat.

---

## UC-051: Missing Recipe Data

**Actor:** User

**Main Flow:**
1. System attempts to load recipe.
2. Data missing or corrupted.
3. System shows error message.
4. System offers fallback or retry.