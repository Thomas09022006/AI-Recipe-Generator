import argparse
import csv
import re
import sys
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.database import SessionLocal
from app.models import Ingredient, Recipe, RecipeIngredient

REQUIRED_COLUMNS = {"title", "ingredients", "instructions"}


def clean_text(value: str | None) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", value).strip()


def normalize_ingredient(value: str) -> str:
    value = clean_text(value).lower()
    value = re.sub(r"^[\d./\s-]+", "", value)
    value = re.sub(
        r"\b(cups?|tbsp|tablespoons?|tsp|teaspoons?|grams?|g|kg|ml|liters?|l|pcs?|pieces?)\b",
        "",
        value,
    )
    value = re.sub(r"[^a-z0-9\s-]", "", value)
    return clean_text(value)


def split_ingredients(raw_ingredients: str) -> list[str]:
    cleaned = clean_text(raw_ingredients)
    if not cleaned:
        return []

    delimiter_pattern = r"\s*(?:,|;|\||\n)\s*"
    ingredients = [clean_text(item) for item in re.split(delimiter_pattern, cleaned)]
    return [item for item in ingredients if item]


def validate_columns(fieldnames: list[str] | None) -> None:
    if not fieldnames:
        raise ValueError("CSV file has no header row.")

    normalized_columns = {column.strip().lower() for column in fieldnames}
    missing_columns = REQUIRED_COLUMNS - normalized_columns
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"CSV is missing required column(s): {missing}")


def read_recipes(csv_path: Path) -> list[dict[str, str | list[str]]]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        validate_columns(reader.fieldnames)

        recipes: list[dict[str, str | list[str]]] = []
        for row_number, row in enumerate(reader, start=2):
            normalized_row = {
                key.strip().lower(): value for key, value in row.items() if key is not None
            }
            title = clean_text(normalized_row.get("title"))
            instructions = clean_text(normalized_row.get("instructions"))
            ingredients = split_ingredients(normalized_row.get("ingredients", ""))

            if not title or not instructions or not ingredients:
                print(f"Skipping row {row_number}: title, ingredients, or instructions is empty.")
                continue

            recipes.append(
                {
                    "title": title,
                    "instructions": instructions,
                    "ingredients": ingredients,
                }
            )

        return recipes


def get_or_create_ingredient(db: Session, ingredient_name: str) -> Ingredient | None:
    normalized_name = normalize_ingredient(ingredient_name)
    if not normalized_name:
        return None

    statement = select(Ingredient).where(Ingredient.normalized_name == normalized_name)
    ingredient = db.execute(statement).scalar_one_or_none()
    if ingredient:
        return ingredient

    ingredient = Ingredient(
        name=clean_text(ingredient_name),
        normalized_name=normalized_name,
    )
    db.add(ingredient)
    db.flush()
    return ingredient


def recipe_exists(db: Session, title: str) -> bool:
    statement = select(Recipe.id).where(Recipe.title == title)
    return db.execute(statement).first() is not None


def insert_recipes(
    db: Session,
    recipes: list[dict[str, str | list[str]]],
    skip_duplicates: bool = True,
) -> tuple[int, int]:
    inserted = 0
    skipped = 0

    for recipe_data in recipes:
        title = str(recipe_data["title"])
        if skip_duplicates and recipe_exists(db, title):
            skipped += 1
            continue

        recipe = Recipe(
            title=title,
            instructions=str(recipe_data["instructions"]),
            source="csv",
        )
        db.add(recipe)
        db.flush()

        ingredient_names = recipe_data["ingredients"]
        assert isinstance(ingredient_names, list)

        seen_ingredient_ids: set[int] = set()
        for ingredient_name in ingredient_names:
            ingredient = get_or_create_ingredient(db, ingredient_name)
            if ingredient is None or ingredient.id in seen_ingredient_ids:
                continue

            seen_ingredient_ids.add(ingredient.id)
            db.add(
                RecipeIngredient(
                    recipe_id=recipe.id,
                    ingredient_id=ingredient.id,
                    note=clean_text(ingredient_name),
                )
            )

        inserted += 1

    db.commit()
    return inserted, skipped


def load_csv(csv_path: Path, skip_duplicates: bool = True) -> tuple[int, int]:
    recipes = read_recipes(csv_path)
    if not recipes:
        return 0, 0

    db = SessionLocal()
    try:
        return insert_recipes(db, recipes, skip_duplicates=skip_duplicates)
    except SQLAlchemyError:
        db.rollback()
        raise
    finally:
        db.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Load recipe CSV data into MySQL.")
    parser.add_argument(
        "csv_path",
        type=Path,
        help="Path to a CSV file with title, ingredients, and instructions columns.",
    )
    parser.add_argument(
        "--allow-duplicates",
        action="store_true",
        help="Insert recipes even when another recipe with the same title exists.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    csv_path = args.csv_path.resolve()

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    inserted, skipped = load_csv(
        csv_path=csv_path,
        skip_duplicates=not args.allow_duplicates,
    )
    print(f"Inserted {inserted} recipe(s). Skipped {skipped} duplicate recipe(s).")


if __name__ == "__main__":
    main()
