from fastapi import FastAPI
from app.api.health import router

app = FastAPI()

app.include_router(
    router,
    prefix="/api/v1",
    tags=["Health"]
)