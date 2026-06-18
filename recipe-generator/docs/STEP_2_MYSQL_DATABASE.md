# Step 2 - MySQL Database

## Database

Database name:

```sql
recipe_ai
```

## Tables

- `users`
- `recipes`
- `ingredients`
- `recipe_ingredients`
- `favorites`
- `search_history`

## Schema File

The complete schema, primary keys, foreign keys, indexes, and sample records are in:

```text
database/schema.sql
```

## Run Command

From the project root:

```bash
mysql -u root -p < database/schema.sql
```

Or from inside the `database` folder:

```bash
mysql -u root -p < schema.sql
```

## Notes

- `recipes` includes cooking time, difficulty, and nutrition columns for upcoming recipe details and nutrition APIs.
- `recipe_ingredients` links recipes to normalized ingredients.
- `favorites` prevents duplicate saved recipes per user.
- `search_history` stores each authenticated user's recent search text.
