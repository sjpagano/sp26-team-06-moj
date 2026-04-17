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
        "author": "username"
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
      "role": "joke-teller"
    }
  },
  "status": "ok"
}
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

## GET /api/v1/auth/me

Returns the currently authenticated user.

### Request
- Method: GET
- Authentication: Required (session cookie)
- Request Body: None

---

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

