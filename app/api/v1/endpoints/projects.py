from fastapi import APIRouter,status
from app.schemas.project import ProjectCreate

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

@router.post("/",status_code=status.HTTP_201_CREATED)
def create_project(project:ProjectCreate):
    return {
        "message": "Project successfully created",
        "project": project
    }

@router.get("/")
def get_projects():
    return{
        "message": "Project list",
        "projects": []
    }

@router.get("/{project_id}")
def get_project(project_id: int):

    return {
        "project_id": project_id
    }