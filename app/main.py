from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title="OmniTask API",
    description="Multi-user project and campaign management API",
    version="1.0.0"
)

app.include_router(
    api_router,
    prefix="/api/v1"
)


@app.get("/")
def root():
    return {"message":"Welcome to OmniTask API"}
