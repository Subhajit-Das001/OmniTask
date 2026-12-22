from pydantic import BaseModel, Field

class ProjectCreate(BaseModel):
    name: str = Field(
        min_length=3,
        max_length=100
    )
    description: str | None = None

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    