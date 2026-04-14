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

## GET /api/v1/jokes

### Method
GET

### Authentication
None required

### Success Response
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