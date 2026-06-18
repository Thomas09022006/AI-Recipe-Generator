from sqlalchemy import Select, func, or_, select
from sqlalchemy.orm import Session, joinedload

from app import models


def _clean_query(value: str | None) -> str | None:
    if value is None:
        return None
    cleaned = " ".join(value.strip().split())
    return cleaned or None


def build_recipe_filter_query(
    name: str | None = None,
    ingredient: str | None = None,
) -> Select[tuple[int]]:
    statement = select(models.Recipe.id)

    recipe_name = _clean_query(name)
    ingredient_name = _clean_query(ingredient)

    if ingredient_name:
        statement = statement.join(models.Recipe.ingredients).join(
            models.RecipeIngredient.ingredient
        )

    filters = []
    if recipe_name:
        filters.append(models.Recipe.title.ilike(f"%{recipe_name}%"))

    if ingredient_name:
        filters.append(
            or_(
                models.Ingredient.name.ilike(f"%{ingredient_name}%"),
                models.Ingredient.normalized_name.ilike(f"%{ingredient_name.lower()}%"),
                models.RecipeIngredient.note.ilike(f"%{ingredient_name}%"),
            )
        )

    if filters:
        statement = statement.where(*filters)

    return statement.distinct()


def search_recipes(
    db: Session,
    name: str | None = None,
    ingredient: str | None = None,
    page: int = 1,
    limit: int = 20,
) -> tuple[list[models.Recipe], int]:
    filtered_ids = build_recipe_filter_query(name=name, ingredient=ingredient)

    count_query = select(func.count()).select_from(filtered_ids.subquery())
    total = db.execute(count_query).scalar_one()

    offset = (page - 1) * limit
    paged_ids = filtered_ids.order_by(models.Recipe.title.asc()).offset(offset).limit(limit)
    statement = (
        select(models.Recipe)
        .options(joinedload(models.Recipe.ingredients).joinedload(models.RecipeIngredient.ingredient))
        .where(models.Recipe.id.in_(paged_ids))
        .order_by(models.Recipe.title.asc())
    )
    recipes = db.execute(statement).unique().scalars().all()
    return recipes, total


def get_recipe_by_id(db: Session, recipe_id: int) -> models.Recipe | None:
    statement = (
        select(models.Recipe)
        .options(joinedload(models.Recipe.ingredients).joinedload(models.RecipeIngredient.ingredient))
        .where(models.Recipe.id == recipe_id)
    )
    return db.execute(statement).unique().scalar_one_or_none()
