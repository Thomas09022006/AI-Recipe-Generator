# Step 3 - FastAPI Backend Setup

## Folder Structure

```text
backend/
|-- .env.example
|-- requirements.txt
`-- app/
    |-- __init__.py
    |-- auth.py
    |-- database.py
    |-- main.py
    |-- models.py
    |-- schemas.py
    |-- routes/
    |   |-- __init__.py
    |   `-- health.py
    `-- services/
        `-- __init__.py
```

## Install Commands

```bash
cd recipe-generator/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Environment

Create a local `.env` from the example:

```bash
copy .env.example .env
```

Then update the MySQL values for your machine.

## Run Command

```bash
uvicorn app.main:app --reload
```

Health check:

```text
GET http://127.0.0.1:8000/health
```

## Generated Backend Pieces

- `database.py` creates the MySQL SQLAlchemy engine and request-scoped DB session dependency.
- `models.py` maps the Step 2 tables with relationships, constraints, and indexes.
- `schemas.py` defines Pydantic response models for users, recipes, ingredients, favorites, search history, and health checks.
- `auth.py` provides password hashing, password verification, and JWT token creation helpers for Step 4.
- `routes/` and `services/` are ready for feature modules.
