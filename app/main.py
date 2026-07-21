import os
import sys
from fastapi import FastAPI
from app.api.routes_workflow import router as workflows_router

app=FastAPI(
    title="Workflow Builder Agent", 
    description="AI_powered no code builder workflow for startups",
    version="0.1.0"
)
@ app.get("/")
def root():
    return{
        "message":"Workflow builder agent is running",
        "status":"ok"
    }
app.include_router(workflows_router,prefix="/api/workflows",tags=["workflows"])