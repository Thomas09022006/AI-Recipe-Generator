# Step 6 - Recipe Search API

## Endpoints

```text
GET /recipes
GET /recipe/{recipe_id}
```

## Search Recipes

Search by recipe name:

```text
GET /recipes?name=rice
```

Search by ingredient:

```text
GET /recipes?ingredient=tomato
```

Search by both:

```text
GET /recipes?name=rice&ingredient=onion&page=1&limit=10
```

Response:

```json
{
  "items": [],
  "total": 0,
  "page": 1,
  "limit": 10
}
```

## Recipe Detail

```text
GET /recipe/1
```

Returns the recipe with ingredient links and ingredient metadata. Missing recipes return `404`.

## Implementation

- `services/recipe_service.py` contains query logic for name search, ingredient search, pagination, and recipe detail lookup.
- `routes/recipes.py` exposes the public recipe search and detail endpoints.
- `schemas.py` includes `RecipeListResponse` for paginated list results.

## Run Command

```bash
cd recipe-generator/backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```
