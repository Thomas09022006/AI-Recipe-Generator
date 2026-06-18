from fastapi import FastAPI

from app.routes import auth
from app.routes import health
from app.routes import recommendations
from app.routes import recipes

app = FastAPI(
    title="AI Recipe Generator API",
    description="Backend API for the AI Recipe Generator and Smart Cooking Assistant.",
    version="0.1.0",
)

app.include_router(auth.router)
app.include_router(health.router)
app.include_router(recommendations.router)
app.include_router(recipes.router)
