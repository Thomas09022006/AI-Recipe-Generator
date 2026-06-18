# Step 4 - Authentication

## Endpoints

```text
POST /register
POST /login
```

## Register

Request:

```json
{
  "name": "Aarav Sharma",
  "email": "aarav@example.com",
  "password": "password123"
}
```

Response:

```json
{
  "id": 1,
  "name": "Aarav Sharma",
  "email": "aarav@example.com",
  "created_at": "2026-06-18T10:00:00",
  "updated_at": "2026-06-18T10:00:00"
}
```

## Login

Request:

```json
{
  "email": "aarav@example.com",
  "password": "password123"
}
```

Response:

```json
{
  "access_token": "jwt-token",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "name": "Aarav Sharma",
    "email": "aarav@example.com",
    "created_at": "2026-06-18T10:00:00",
    "updated_at": "2026-06-18T10:00:00"
  }
}
```

## Implementation

- `auth.py` handles bcrypt password hashing, password validation, JWT creation, and current-user token validation.
- `routes/auth.py` exposes registration and login routes.
- `services/user_service.py` contains user lookup and creation database logic.
- `schemas.py` contains request and response models for auth.

## Run Commands

```bash
cd recipe-generator/backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

Open the API docs:

```text
http://127.0.0.1:8000/docs
```
