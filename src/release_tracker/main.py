from fastapi import FastAPI
from pydantic import BaseModel

class ProjectRead(BaseModel):
    id:int
    name:str
    slug:str

app = FastAPI(title="Release Tracker API")

# @app.get("/projects")
# def list_projects() -> list[dict]:
#     return [
#         {"id": 1, "name": "Project 1"},
#         {"id": 2, "name": "Project 2"},
#         {"id": 3, "name": "Project 3"}
#     ]

@app.get("/projects/{project_id}",response_model=ProjectRead)
def get_project(project_id:int):
    return mock_database.get(project_id)

@app.get("/projects")
def list_projects(name:str|None=None):
    projects = list(mock_database.values())
    if name is None:
        return projects
    return [p for p in projects if p.name==name]



mock_database: dict[int, ProjectRead] = {
    1: ProjectRead(id=1, name="Frontend Redesign", slug="frontend-redesign"),
    2: ProjectRead(id=2, name="API v2", slug="api-v2"),
    3: ProjectRead(id=3, name="Database Migration", slug="database-migration"),
}