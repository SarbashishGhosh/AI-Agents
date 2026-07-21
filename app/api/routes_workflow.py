import os
import sys
from fastapi import APIRouter
from pydantic import BaseModel

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.agents.planner import build_workflow_plan

router=APIRouter()

class Workflowrequest(BaseModel):
    prompt:str

@router.post("/generate")
def generate_workflow(data: Workflowrequest):
    plan=build_workflow_plan(data.prompt)
    return{
        "success":True,
        "workflow_plan":plan.model_dump()
    }

