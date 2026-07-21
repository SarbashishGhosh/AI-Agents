from pydantic import BaseModel, Field
from typing import List,Optional,Literal

class WorkflowStep(BaseModel):
    step_id: str
    step_type:Literal["trigger","action","condition","delay"]
    name: str
    tool:Optional[str] = None
    description: Optional[str] = None

class WorkflowPlan(BaseModel):
    goal: str = Field(...,description="User's workflow goal")
    steps: List[WorkflowStep]
    notes: Optional[str] = None
    