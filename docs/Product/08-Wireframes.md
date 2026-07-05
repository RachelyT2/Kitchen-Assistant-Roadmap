# Kitchen Assistant

> Wireframes

---

| Field | Value |
|--------|-------|
| Document | Wireframes |
| Version | 1.0 |
| Status | Draft |
| Owner | UX / Product |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. Design Principles
3. Screen 1: Home Screen
4. Screen 2: Recipe Search
5. Screen 3: Recipe Details
6. Screen 4: Cooking Session
7. Screen 5: Voice Overlay Mode
8. Screen 6: Timer View
9. Screen 7: Settings
10. Navigation Model

---

# 1. Overview

This document defines the structural layout of the Kitchen Assistant interface.

It describes screen composition, not visual styling.

---

# 2. Design Principles

- Large, readable UI elements
- Minimal interaction during cooking
- Voice-first experience
- High contrast for kitchen environments
- Always-visible cooking state
- No deep navigation during active cooking

---

# 3. Screen 1: Home Screen

```
-------------------------------------------------
| Kitchen Assistant                             |
|-----------------------------------------------|
| [ Search for a recipe... ] (Voice Enabled)    |
|                                               |
| Quick Actions:                                |
|  - Start Cooking                              |
|  - Favorites                                  |
|  - Recent Recipes                             |
|                                               |
| Current Session (if active):                  |
|  "Chicken Pasta - Step 4 of 12"               |
-------------------------------------------------
```

---

# 4. Screen 2: Recipe Search

```
-------------------------------------------------
| Search Results                                |
|-----------------------------------------------|
| • Chocolate Cake                              |
| • Vanilla Cake                                |
| • Chocolate Muffins                           |
|                                               |
| Filters:                                      |
| [Time] [Ingredients] [Difficulty]             |
-------------------------------------------------
```

---

# 5. Screen 3: Recipe Details

```
-------------------------------------------------
| Chocolate Cake                                |
|-----------------------------------------------|
| Ingredients                                   |
| - Flour                                       |
| - Sugar                                       |
| - Eggs                                        |
|                                               |
| Steps Preview                                 |
| 1. Mix ingredients                            |
| 2. Preheat oven                              |
| 3. Bake                                       |
|                                               |
| [ Start Cooking ]                             |
-------------------------------------------------
```

---

# 6. Screen 4: Cooking Session (Main Screen)

```
-------------------------------------------------
| Cooking: Chocolate Cake                       |
| Step 4 / 12                                   |
|-----------------------------------------------|
| "Mix flour and sugar in a bowl."              |
|                                               |
| Voice Commands:                               |
| [Next] [Repeat] [Pause]                       |
|                                               |
| Timer: 00:08:21                               |
|                                               |
| Ingredient Panel (collapsed)                  |
-------------------------------------------------
```

---

# 7. Screen 5: Voice Overlay Mode

```
-------------------------------------------------
| LISTENING...                                  |
|-----------------------------------------------|
| "I didn't understand. Please repeat."         |
|                                               |
| [Microphone Active Indicator]                 |
-------------------------------------------------
```

---

# 8. Screen 6: Timer View

```
-------------------------------------------------
| Active Timers                                 |
|-----------------------------------------------|
| • Oven - 12:00 min (remaining 05:32)         |
| • Dough - 10:00 min (remaining 02:10)        |
|                                               |
| [Add Timer]                                   |
-------------------------------------------------
```

---

# 9. Screen 7: Settings

```
-------------------------------------------------
| Settings                                      |
|-----------------------------------------------|
| Voice Language                                |
| Offline Mode                                 |
| Display Brightness                           |
| Recipe Sync                                  |
|                                               |
| [Reset Device]                               |
-------------------------------------------------
```

---

# 10. Navigation Model

- Home is always entry point
- Cooking session overrides navigation
- Voice mode can be activated from any screen
- Settings are outside cooking flow
- No deep nested menus during active cooking

---