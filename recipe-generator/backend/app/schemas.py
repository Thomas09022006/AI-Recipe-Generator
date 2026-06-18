from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserRead


class IngredientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    normalized_name: str


class RecipeIngredientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    recipe_id: int
    ingredient_id: int
    quantity: str | None = None
    unit: str | None = None
    note: str | None = None
    ingredient: IngredientRead | None = None


class RecipeBase(BaseModel):
    title: str
    instructions: str
    cooking_time_minutes: int | None = None
    difficulty: str = "easy"
    calories: Decimal | None = None
    protein_g: Decimal | None = None
    carbs_g: Decimal | None = None
    fat_g: Decimal | None = None
    source: str | None = "manual"


class RecipeRead(RecipeBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
    ingredients: list[RecipeIngredientRead] = Field(default_factory=list)


class RecipeListResponse(BaseModel):
    items: list[RecipeRead]
    total: int
    page: int
    limit: int


class RecommendationRequest(BaseModel):
    ingredients: str = Field(min_length=1, max_length=500)


class RecipeRecommendation(BaseModel):
    recipe: RecipeRead
    score: float


class RecommendationResponse(BaseModel):
    items: list[RecipeRecommendation]


class FavoriteRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    recipe_id: int
    created_at: datetime
    recipe: RecipeRead | None = None


class SearchHistoryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    query_text: str
    created_at: datetime


class HealthCheck(BaseModel):
    status: str
