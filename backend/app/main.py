from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="SkillSync AI",
    description="AI Resume Screener & Job Matcher",
    version="1.0.0"
)

app.include_router(router)