# Step 5 - Dataset Loading

## Dataset Format

CSV files must include these columns:

```text
title,ingredients,instructions
```

Example:

```csv
title,ingredients,instructions
Tomato Onion Rice,"rice, onion, tomato","Cook rice with onion and tomato."
```

## Generated Files

- `backend/load_recipes.py` reads, cleans, and inserts CSV recipes into MySQL.
- `datasets/sample_recipes.csv` provides a small test dataset.

## Loader Behavior

- Trims extra whitespace from titles, ingredients, and instructions.
- Splits ingredients separated by commas, semicolons, pipes, or new lines.
- Normalizes ingredient names for the `ingredients.normalized_name` column.
- Inserts recipes into `recipes`.
- Inserts new ingredients into `ingredients`.
- Links recipes and ingredients through `recipe_ingredients`.
- Skips duplicate recipe titles by default.

## Run Command

Make sure the Step 2 schema has already been created in MySQL, then run:

```bash
cd recipe-generator/backend
venv\Scripts\activate
python load_recipes.py ..\datasets\sample_recipes.csv
```

To allow duplicate recipe titles:

```bash
python load_recipes.py ..\datasets\sample_recipes.csv --allow-duplicates
```

## Environment

The loader uses the same database settings as the FastAPI app:

```text
DB_HOST
DB_PORT
DB_USER
DB_PASSWORD
DB_NAME
```
