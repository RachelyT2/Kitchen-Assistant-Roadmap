
# Kitchen Assistant

> API Design Specification

---

| Field | Value |
|--------|-------|
| Document | API Spec |
| Version | 1.0 |
| Status | Draft |
| Owner | Engineering Team |
| Last Updated | July 2026 |

---

# Table of Contents

1. Overview
2. API Principles
3. Authentication Model
4. Recipe APIs
5. Cooking Session APIs
6. Voice APIs
7. Timer APIs
8. System APIs
9. Error Format
10. Offline API Strategy

---

# 1. Overview

This document defines all system APIs used by Kitchen Assistant.

APIs are designed for:
- Mobile App
- Embedded Device
- Cloud Services

---

# 2. API Principles

- REST-like structure
- Stateless requests (except sessions)
- Versioned endpoints (/v1/)
- Consistent error format
- Offline-compatible fallback layer

---

# 3. Authentication Model

For MVP:
- Device-based authentication
- Local token stored on device

Future:
- User accounts
- Cloud authentication (JWT)

---

# 4. Recipe APIs

## 4.1 Search Recipes

```
POST /v1/recipes/search
```

### Request:
```json
{
  "query": "chocolate cake",
  "filters": {
    "maxTime": 60,
    "ingredients": ["chocolate"]
  }
}
```

### Response:
```json
{
  "results": [
    {
      "id": "r1",
      "name": "Chocolate Cake",
      "difficulty": "medium"
    }
  ]
}
```

---

## 4.2 Get Recipe Details

```
GET /v1/recipes/{id}
```

### Response:
```json
{
  "id": "r1",
  "name": "Chocolate Cake",
  "steps": [
    {
      "index": 1,
      "text": "Mix ingredients",
      "duration": 120
    }
  ],
  "ingredients": [
    {
      "name": "flour",
      "amount": "2 cups"
    }
  ]
}
```

---

# 5. Cooking Session APIs

## 5.1 Start Session

```
POST /v1/cooking/start
```

### Request:
```json
{
  "recipeId": "r1"
}
```

### Response:
```json
{
  "sessionId": "s123",
  "currentStep": 1
}
```

---

## 5.2 Update Step

```
POST /v1/cooking/step
```

### Request:
```json
{
  "sessionId": "s123",
  "action": "NEXT"
}
```

---

## 5.3 Get Session State

```
GET /v1/cooking/{sessionId}
```

---

# 6. Voice APIs

## 6.1 Send Voice Input

```
POST /v1/voice/intent
```

### Request:
```json
{
  "sessionId": "s123",
  "text": "next step"
}
```

### Response:
```json
{
  "intent": "NEXT_STEP",
  "confidence": 0.98
}
```

---

# 7. Timer APIs

## 7.1 Create Timer

```
POST /v1/timers
```

### Request:
```json
{
  "sessionId": "s123",
  "duration": 600,
  "label": "pasta"
}
```

---

## 7.2 Get Active Timers

```
GET /v1/timers/{sessionId}
```

---

# 8. System APIs

## 8.1 Health Check

```
GET /v1/system/health
```

---

## 8.2 Sync Local Data

```
POST /v1/system/sync
```

---

# 9. Error Format

All errors:

```json
{
  "error": {
    "code": "RECIPE_NOT_FOUND",
    "message": "Recipe does not exist",
    "severity": "medium"
  }
}
```

---

# 10. Offline Strategy

If offline:
- API calls routed to local service layer
- Same interface, different implementation
- Cloud endpoints disabled automatically
```
```

---

