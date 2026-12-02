"""Agent evaluation endpoint."""
from fastapi import APIRouter, Depends, HTTPException
from app.db.database import get_db
from app.db.models import Elderly
from app.security import current_user, ingest_auth
from app.services.people import target_person
from app.agent.service import run_agent

router = APIRouter(prefix="/agent", tags=["agent"])

@router.post("/elderly/{elderly_id}/evaluate")
def evaluate_agent(elderly_id: int, db=Depends(get_db), user=Depends(ingest_auth)):
    """Evaluate an elderly person's current context and return an auditable decision.

    Authentication follows the existing device-key or caregiver token pattern.
    The target_person helper enforces the project's existing access policy.
    """
    try:
        elderly = target_person(db, user, elderly_id)
    except Exception as exc:
        # Preserve existing authorization behavior without leaking internal details.
        raise HTTPException(status_code=404, detail="Person not found or not accessible") from exc
    return run_agent(db, elderly)
