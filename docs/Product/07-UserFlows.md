# Kitchen Assistant

> User Flows

---

| Field | Value |
|--------|-------|
| Document | User Flows |
| Version | 1.0 |
| Status | Draft |
| Owner | Product + UX |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Flow Principles
3. Flow 1: Find and Start Recipe
4. Flow 2: Voice-Guided Cooking Session
5. Flow 3: Ingredient Substitution Flow
6. Flow 4: Timer Flow
7. Flow 5: Resume Session Flow
8. Error Recovery Flows

---

# 1. Overview

This document defines end-to-end user flows in Kitchen Assistant.

Unlike Use Cases, which describe interactions, User Flows describe the *experience path* through the system.

---

# 2. Flow Principles

- Voice-first interaction
- Minimal screen dependency
- Continuous context awareness
- No unnecessary user decisions during cooking
- Always allow interruption and recovery

---

# 3. Flow 1: Find and Start Recipe

```
User → Search Recipe → View Results → Select Recipe → Start Cooking → First Step Displayed
```

### Detailed Flow:

1. User says: “I want to make chocolate cake”
2. System searches local recipes
3. System displays top results
4. User selects a recipe
5. System shows recipe summary
6. System asks: “Start cooking?”
7. User confirms
8. Cooking session begins
9. First step is displayed and read aloud

---

# 4. Flow 2: Voice-Guided Cooking Session

```
Start Session → Step Display → Voice Commands Loop → Step Progression → Completion
```

### Loop Behavior:

- User hears step
- User executes step
- User says:
  - “next”
  - “repeat”
  - “how much?”
  - “pause”

### System Response:

- Updates step state
- Reads next instruction
- Maintains cooking context

---

# 5. Flow 3: Ingredient Substitution Flow

```
User Question → Context Detection → Substitution Engine → Response → Optional Update
```

### Steps:

1. User says: “I don’t have butter”
2. System detects ingredient context
3. System checks substitution rules
4. System responds:
   - Suggests alternatives
   - Explains ratio changes
5. User optionally accepts substitution
6. System updates recipe context

---

# 6. Flow 4: Timer Flow

```
User Command → Timer Creation → Countdown → Alert → Acknowledgement
```

### Steps:

1. User says: “set timer for 10 minutes”
2. System creates timer
3. Timer displayed on screen
4. Countdown runs in background
5. When finished:
   - Sound alert
   - Voice notification
6. User acknowledges or dismisses

---

# 7. Flow 5: Resume Session Flow

```
App Launch → Detect Saved Session → Prompt User → Restore State → Continue Cooking
```

### Steps:

1. User opens Kitchen Assistant
2. System checks local storage
3. System detects unfinished session
4. System asks:
   “Resume cooking chicken pasta?”
5. User confirms
6. System restores:
   - Current step
   - Timers
   - Ingredient state
7. Cooking continues seamlessly

---

# 8. Error Recovery Flows

---

## 8.1 Voice Not Recognized

```
User Speech → No Match → Clarification Prompt → Retry Input
```

System response:
- “I didn’t understand, please repeat.”

---

## 8.2 Missing Recipe Data

```
Load Recipe → Data Missing → Error Message → Retry / Back Navigation
```

System response:
- Offer fallback or return to search

---

## 8.3 Offline Limitation

```
User Action → No Internet → Switch to Offline Mode → Reduced Features
```

System behavior:
- Disable cloud search
- Continue local cooking

---