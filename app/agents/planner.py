from app.models.workflow import WorkflowPlan,WorkflowStep

def build_workflow_plan(user_prompt:str) -> WorkflowPlan:
    prompt=user_prompt.lower()

    steps=[]

    if "form" in prompt or "lead" in prompt:
        steps.append(
            WorkflowStep(
                step_id="trigger_1",
                step_type="trigger",
                name="New Form Submission",
                tool="webhook",
                description="Start workflow when a lead submits a form.",

            )
        )

    if "slack" in prompt:
        steps.append(
            WorkflowStep(
                step_id="action_1",
                step_type="action",
                name="Send Slack Notification",
                tool="slack",
                description="Notify the team in Slack.",
            )
        )

    if "hubspot" in prompt:
        steps.append(
            WorkflowStep(
                step_id="action_2",
                step_type="action",
                name="crete HubSpot Contact",
                tool="hubspot",
                description="Create or update the lead in Hubspot.",
            )
        )

    if not steps:
        steps.append(
            WorkflowStep(
                step_id="action_1",
                step_type="action",
                name="Manual Review",
                tool="human_review",
                description="No known automation pattern matched,so send for review.",


            )
        )

        return WorkflowPlan(
            goal=user_prompt,
            steps=steps,
            notes="This is the first version of workflow planner."
        )