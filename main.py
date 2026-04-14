from fastapi import FastAPI
from routers import resume

app = FastAPI(
    title="AI Resume Analyzer",
    description="LLM-powered resume analysis using HuggingFace",
    version="1.0.0"
)

app.include_router(resume.router)

@app.get("/")
def root():
    return {"message": "Resume Analyzer API is running!"}