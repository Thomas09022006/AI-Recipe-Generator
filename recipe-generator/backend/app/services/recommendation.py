from dataclasses import dataclass

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app import models


@dataclass(frozen=True)
class RecommendationResult:
    recipe: models.Recipe
    score: float


def _recipe_document(recipe: models.Recipe) -> str:
    ingredient_terms = []
    for recipe_ingredient in recipe.ingredients:
        if recipe_ingredient.ingredient:
            ingredient_terms.append(recipe_ingredient.ingredient.name)
            ingredient_terms.append(recipe_ingredient.ingredient.normalized_name)
        if recipe_ingredient.note:
            ingredient_terms.append(recipe_ingredient.note)

    return " ".join(
        [
            recipe.title,
            recipe.instructions,
            " ".join(ingredient_terms),
        ]
    )


def _normalize_input(value: str) -> str:
    return " ".join(value.lower().strip().split())


def _has_searchable_terms(value: str) -> bool:
    terms = [term for term in value.split() if term not in ENGLISH_STOP_WORDS]
    return bool(terms)


def get_recommendations(
    db: Session,
    ingredients: str,
    limit: int = 5,
) -> list[RecommendationResult]:
    user_input = _normalize_input(ingredients)
    if not user_input or not _has_searchable_terms(user_input):
        return []

    statement = (
        select(models.Recipe)
        .options(joinedload(models.Recipe.ingredients).joinedload(models.RecipeIngredient.ingredient))
        .order_by(models.Recipe.title.asc())
    )
    recipes = db.execute(statement).unique().scalars().all()
    if not recipes:
        return []

    documents = [_recipe_document(recipe) for recipe in recipes]
    if not any(_has_searchable_terms(_normalize_input(document)) for document in documents):
        return []

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(documents + [user_input])

    input_vector = matrix[-1]
    recipe_vectors = matrix[:-1]
    scores = cosine_similarity(input_vector, recipe_vectors).flatten()

    ranked_indexes = scores.argsort()[::-1][:limit]
    results = [
        RecommendationResult(recipe=recipes[index], score=round(float(scores[index]), 4))
        for index in ranked_indexes
        if scores[index] > 0
    ]
    return results
