# Step 1 - Project Structure

## Folder Structure

```text
recipe-generator/
|-- frontend/
|   |-- public/
|   |-- src/
|   |   |-- main.jsx
|   |   `-- styles.css
|   |-- index.html
|   |-- package.json
|   `-- vite.config.js
|-- backend/
|   |-- app/
|   |   |-- __init__.py
|   |   `-- main.py
|   `-- requirements.txt
|-- database/
|-- datasets/
`-- docs/
```

## Frontend Installation

```bash
cd recipe-generator/frontend
npm install
npm run dev
```

The frontend uses React, Vite, React Router, Axios, and CSS.

## Backend Installation

```bash
cd recipe-generator/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The backend uses FastAPI and is prepared for SQLAlchemy, Pydantic, and MySQL through PyMySQL.

## Database

MySQL schema files were added in Step 2. The database name is:

```sql
recipe_ai
```
