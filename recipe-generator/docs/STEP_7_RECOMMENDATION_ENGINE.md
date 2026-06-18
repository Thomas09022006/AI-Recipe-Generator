# Step 7 - Recommendation Engine

## Endpoint

```text
POST /recommendations
```

## Request

```json
{
  "ingredients": "Rice Onion Tomato"
}
```

Optional query parameter:

```text
POST /recommendations?limit=5
```

## Response

```json
{
  "items": [
    {
      "recipe": {
        "id": 1,
        "title": "Tomato Onion Rice",
        "instructions": "...",
        "cooking_time_minutes": 30,
        "difficulty": "easy",
        "calories": 410,
        "protein_g": 8.5,
        "carbs_g": 78,
        "fat_g": 7,
        "source": "manual",
        "created_at": "2026-06-18T10:00:00",
        "updated_at": "2026-06-18T10:00:00",
        "ingredients": []
      },
      "score": 0.8421
    }
  ]
}
```

## Process

- Load recipes and ingredient relationships from MySQL.
- Build a text document per recipe from title, instructions, ingredient names, normalized names, and ingredient notes.
- Vectorize recipe documents plus user input with TF-IDF.
- Compare the user input vector against recipe vectors with cosine similarity.
- Return the top matching recipes, defaulting to top 5.

## Generated Files

- `services/recommendation.py`
- `routes/recommendations.py`
- Updated `schemas.py`
- Updated `requirements.txt` with `scikit-learn`

## Run Command

```bash
cd recipe-generator/backend
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
