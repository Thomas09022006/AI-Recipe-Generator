from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RecipeListResponse, RecipeRead
from app.services.recipe_service import get_recipe_by_id, search_recipes

router = APIRouter(tags=["recipes"])


@router.get("/recipes", response_model=RecipeListResponse)
def list_recipes(
    name: str | None = Query(default=None, description="Search by recipe name."),
    ingredient: str | None = Query(default=None, description="Search by ingredient."),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    recipes, total = search_recipes(
        db=db,
        name=name,
        ingredient=ingredient,
        page=page,
        limit=limit,
    )
    return {
        "items": recipes,
        "total": total,
        "page": page,
        "limit": limit,
    }


@router.get("/recipe/{recipe_id}", response_model=RecipeRead)
def recipe_detail(recipe_id: int, db: Session = Depends(get_db)):
    recipe = get_recipe_by_id(db, recipe_id)
    if recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found",
        )
    return recipe
