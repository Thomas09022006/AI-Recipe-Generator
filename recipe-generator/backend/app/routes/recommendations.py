from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RecommendationRequest, RecommendationResponse
from app.services.recommendation import get_recommendations

router = APIRouter(tags=["recommendations"])


@router.post("/recommendations", response_model=RecommendationResponse)
def recommend_recipes(
    payload: RecommendationRequest,
    limit: int = Query(default=5, ge=1, le=20),
    db: Session = Depends(get_db),
):
    results = get_recommendations(
        db=db,
        ingredients=payload.ingredients,
        limit=limit,
    )
    return {
        "items": [
            {
                "recipe": result.recipe,
                "score": result.score,
            }
            for result in results
        ]
    }
