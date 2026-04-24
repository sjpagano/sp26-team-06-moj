# Ministry of Jokes API

## GET /api/v1/jokes/count

Returns the total number of jokes in the database.

---

### Request
- **Method:** GET
- **Authentication:** Not required
- **Query Parameters:** None
- **Request Body:** None

---

### Success Response (200 OK)

```json
{
  "data": { "count": 42 },
  "status": "ok"
}
```

### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| INTERNAL_ERROR    | 500         | Unable to retrieve jokes      |

-----

## GET /api/v1/jokes

Returns a list of jokes. Requires authentication and enforces the “take a penny” rule.  
Flagged jokes (flagged=true) are hidden from regular users.

---

### Request
- **Method:** GET
- **Authentication:** Required (session cookie)
- **Query Parameters:** None
- **Request Body:** None

---

### Success Response (200 OK)

```json
{
  "data": {
    "jokes": [
      {
        "id": 1,
        "text": "Example joke",
        "author": "username",
         "ai_rating": null
      }
    ]
  },
  "status": "ok"
}
```

### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| UNAUTHORIZED      | 401         | User is not logged in         |
| HAS_NOT_SUBMITTED | 403         | User has not submitted a joke |
| INTERNAL_ERROR    | 500         | Unable to retrieve jokes      |

### Change Log

ICEX 12: Changed from public to authenticated. Added ‘take a penny’

-----

## POST /api/v1/auth/register

Creates a new user account.

---

### Request
- **Method**: POST
- **Authentication:** Not required
- **Request Body:**
```json
{
  "username": "newuser",
  "password": "secret123"
}
```

---

### Success Response (201 Created)
```json
{
  "data": {
    "user": {
      "username": "newuser"
    }
  },
  "status": "ok"
}
```
### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| VALIDATION_ERROR  | 422         | Missing or invalid fields     |
| CONFLICT          | 409         | Username already exists       |
| INTERNAL_ERROR    | 500         | Server error                  |

-----

## POST /api/v1/auth/login

Logs in a user and creates a session.

### Request
- **Method:** POST
- **Authentication:** Not required
- **Request Body:**
```json
{
  "username": "alice",
  "password": "password"
}
```

---

### Success Response (200 OK)
```json
{
  "data": {
    "user": {
      "id": 2,
      "username": "alice",
      "role": "user"
    }
  },
  "status": "ok"
}
```
```markdown
**Note:** The `role` field will be either `"user"` or `"admin"` depending on the user's permissions.
```

### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| UNAUTHORIZED      | 401         | Invalid username or password  |
| VALIDATION_ERROR  | 422	        | Missing fields                | 
| INTERNAL_ERROR	  | 500	        | Server error                  |

-----

## POST /api/v1/auth/logout

Logs out the current user and clears the session.

### Request
- **Method:** POST
- **Authentication:** Required (session cookie)
- **Request Body:** None

---

### Success Response (200 OK)
```json
{
  "data": {
    "message": "Logged out successfully"
  },
  "status": "ok"
}
```
### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| UNAUTHORIZED      | 401         | User is not authenticated     |

-----
## POST /api/v1/jokes/<id>/rate

Triggers an AI-generated rating for a joke using Ollama.

---

### Request
- **Method:** POST
- **Authentication:** Required (session cookie)
- **Request Body:** None

---

### Success Response (200 OK)

```json
{
  "data": {
    "joke_id": 1,
    "ai_rating": 7
  },
  "status": "ok"
}
### Error Responses

| Code                | HTTP Status | Desc.                            |
|---------------------|------------|----------------------------------|
| OLLAMA_UNAVAILABLE  | 503        | AI rating service is unavailable |

---

### Notes

- `ai_rating` may be `null` if no valid number is parsed from the AI response.

-----
## GET /api/v1/auth/me

Returns the currently authenticated user.

### Request
- Method: GET
- Authentication: Required (session cookie)
- Request Body: None


### Success Response (200 OK)
```json
{
  "data": {
    "user": {
      "id": 2,
      "username": "alice",
      "role": "joke-teller",
      "has_submitted": true
    }
  },
  "status": "ok"
}
```
### Error Responses

| Code              | HTTP Status | Desc.                         |
| ----------------- | ----------- | ----------------------------- |
| UNAUTHORIZED      | 401         | User is not authenticated     |

-----

## GET /api/v1/admin/jokes

Returns all jokes. Admin-only endpoint. Supports optional filtering by flagged status.

---

### Request
- **Method:** GET
- **Authentication:** Required (Admin only — requires role == 'admin')
- **Query Parameters:**
  - `flagged=true` (optional) — returns only flagged jokes
- **Request Body:** None

---

### Success Response (200 OK)

```json
{
  "data": {
    "jokes": [
      {
        "id": 1,
        "text": "Example joke",
        "author": "username",
        "flagged": false,
        "ai_rating": null
      }
    ]
  },
  "status": "ok"
}
```

### Error Responses

| Code           | HTTP Status | Desc.                    |
| -------------- | ----------- | ------------------------ |
| UNAUTHORIZED   | 401         | User is not logged in    |
| FORBIDDEN      | 403         | User is not an admin     |
| INTERNAL_ERROR | 500         | Unable to retrieve jokes |

-----

## DELETE `/api/v1/admin/jokes/<id>`

Deletes a joke permanently. Admin-only endpoint.

---

### Request
- **Method:** DELETE
- **Authentication:** Required (Admin only — requires role == 'admin')
- **Request Body:** None

---

### Success Response (204 No Content)

(No response body)

### Error Responses

| Code         | HTTP Status | Desc.                  |
| ------------ | ----------- | ---------------------- |
| UNAUTHORIZED | 401         | User is not logged in  |
| FORBIDDEN    | 403         | User is not an admin   |
| NOT_FOUND    | 404         | Joke not found         |

-----

## PATCH `/api/v1/admin/jokes/<id>/flag`

Flags or unflags a joke. Admin-only endpoint.

---

### Request
- **Method:** PATCH
- **Authentication:** Required (Admin only — requires role == 'admin')
- **Request Body:**
```json
{
  "flagged": true
}
```

---

### Success Response (200 OK)

```json
{
  "data": {
    "joke": {
      "id": 1,
      "flagged": true
    }
  },
  "status": "ok"
}
```

### Error Responses

| Code              | HTTP Status | Desc.                              |
| ----------------- | ----------- | ---------------------------------- |
| UNAUTHORIZED      | 401         | User is not logged in              |
| FORBIDDEN         | 403         | User is not an admin               |
| NOT_FOUND         | 404         | Joke not found                     |
| VALIDATION_ERROR  | 422         | Missing or invalid 'flagged' field |

-----

## GET /api/v1/admin/users

Returns all users with their roles and joke counts. Admin-only endpoint.

---

### Request
- **Method:** GET
- **Authentication:** Required (Admin only — requires role == 'admin')
- **Request Body:** None

---

### Success Response (200 OK)

```json
{
  "data": {
    "users": [
      {
        "id": 1,
        "username": "alice",
        "role": "admin",
        "joke_count": 3
      }
    ]
  },
  "status": "ok"
}
```

### Error Responses

| Code         | HTTP Status | Desc.                          |
| ------------ | ----------- | ------------------------------ |
| UNAUTHORIZED | 401         | User is not logged in          |
| FORBIDDEN    | 403         | User is not an admin           |

-----

## PATCH `/api/v1/admin/users/<id>/role`

Updates a user's role. Admin-only endpoint.

---

### Request
- **Method:** PATCH
- **Authentication:** Required (Admin only — requires role == 'admin')
- **Request Body:**
```json
{
  "role": "admin"
}
```

---

### Success Response (200 OK)

```json
{
  "data": {
    "user": {
      "id": 1,
      "username": "alice",
      "role": "admin"
    }
  },
  "status": "ok"
}
```

### Error Responses

| Code              | HTTP Status | Desc.                          |
| ----------------- | ----------- | ------------------------------ |
| UNAUTHORIZED      | 401         | User is not logged in          |
| FORBIDDEN         | 403         | User is not an admin           |
| NOT_FOUND         | 404         | User not found                 |
| VALIDATION_ERROR  | 422         | Invalid role value             |

-----

## Data Model

### Joke

- **flagged** (boolean, default: false)  
  Indicates whether a joke has been flagged for moderation.  
  Flagged jokes are hidden from regular users but visible to admins.
- **ai_rating** (integer, nullable)  
  AI-generated rating from 1–10. May be null if parsing fails.  
  *(Added in ICEX 14)*
---

### User

- **role** (string: 'user' | 'admin', default: 'user')  
  Determines access to admin endpoints.  
  Enforced by the @admin_required decorator.

