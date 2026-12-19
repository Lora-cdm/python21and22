from fastapi import FastAPI
from models import Developer, Project

app = FastAPI()

@app.post("/developers")
def create_developer(developer:Developer):
    return {"message":"developer created successfully","developer":developer}

@app.post("/projects")
def create_project(project:Project):
    return {"message":"project created successfully","project":project}

@app.get("/projects")
def get_projects():
    sample_project=Project(
        title="Sample Project",
        description="Sample",
        language=["Python", "Rust"],
        lead_Developer=Developer(name="Donjeta", exeprience=10)
    )
    return {"projects":sample_project}