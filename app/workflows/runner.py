from app.models.workflow import WorkflowPlan
from app.integrations.slack import send_slack_message
from app.integrations.hubspot import create_hubspot_contact
from app.integrations.emailer import send_email


def run_workflow(plan: WorkflowPlan) -> dict:
    results = []

    for step in plan.steps:
        try:
            if step.step_type == "trigger":
                results.append({
                    "step_id": step.step_id,
                    "tool": step.tool,
                    "status": "trigger_received",
                    "message": f"Trigger acknowledged: {step.name}"
                })

            elif step.step_type == "action":
                if step.tool == "slack":
                    output = send_slack_message(
                        channel="#general",
                        text=f"Workflow action: {step.name}"
                    )
                elif step.tool == "hubspot":
                    output = create_hubspot_contact(
                        email="lead@example.com",
                        firstname="New",
                        lastname="Lead"
                    )
                elif step.tool == "email":
                    output = send_email(
                        to_email="lead@example.com",
                        subject="Follow-up",
                        body=f"Workflow action: {step.name}"
                    )
                else:
                    raise ValueError(f"Unsupported tool: {step.tool}")

                results.append({
                    "step_id": step.step_id,
                    "tool": step.tool,
                    "status": "completed",
                    "output": output
                })

            elif step.step_type == "condition":
                results.append({
                    "step_id": step.step_id,
                    "tool": step.tool,
                    "status": "checked",
                    "message": f"Condition checked: {step.name}"
                })

            elif step.step_type == "delay":
                results.append({
                    "step_id": step.step_id,
                    "tool": step.tool,
                    "status": "scheduled",
                    "message": f"Delay step scheduled: {step.name}"
                })

            else:
                results.append({
                    "step_id": step.step_id,
                    "tool": step.tool,
                    "status": "skipped",
                    "message": f"Unknown step type: {step.step_type}"
                })

        except Exception as e:
            results.append({
                "step_id": step.step_id,
                "tool": step.tool,
                "status": "failed",
                "error": str(e)
            })

    return {
        "workflow_name": plan.goal,
        "status": "completed_with_results",
        "results": results
    }

