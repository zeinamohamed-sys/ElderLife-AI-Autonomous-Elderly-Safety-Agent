"""Agent orchestration using the project's existing risk engine."""
from app.services.risk_service import signals, evaluate
from app.agent.decision import decide

def run_agent(db, elderly):
    """Gather existing context, run existing risk evaluation, and return a trace.

    Side effects are limited to the existing evaluate() behavior (risk log and
    alert creation/update). Messaging remains owned by the established alert
    notification workflow so the agent cannot bypass safety/notification rules.
    """
    context = signals(db, elderly)
    risk = evaluate(db, elderly)
    decision = decide(context, risk)
    return {
        "agent": "ElderLife Safety Agent",
        "version": "mvp-1",
        "elderly_id": elderly.id,
        "risk": risk,
        "decision": decision.to_dict(),
        "execution": {
            "status": "delegated_to_existing_workflow" if decision.action in
                      ("notify_caregiver", "escalate_caregiver") else "recommendation_only",
            "note": "Existing alert workflow remains authoritative; this agent does not diagnose or contact emergency services."
        }
    }
