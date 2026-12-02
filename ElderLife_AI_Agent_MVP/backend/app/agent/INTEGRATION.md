# ElderLife AI Agent MVP integration

This ZIP is an **agent implementation add-on**, not a full export of the private/local project. It contains the agent policy, orchestrator, API router, and tests. Copy these files into the matching paths in the repository.

## Connect the route

In `backend/app/main.py`:

1. Add `agent` to the existing import from `app.api`.
2. Add `agent` to the tuple of routers passed to `app.include_router`.

Example:

```python
from app.api import agent  # add to the existing import list
# add agent to the existing router tuple:
app.include_router(agent.router)
```

## Endpoint

`POST /agent/elderly/{elderly_id}/evaluate`

Uses the existing auth dependency and `target_person` access check. It calls the existing `signals()` and `evaluate()` risk engine, then returns an explicit decision and trace. The existing risk engine remains responsible for alert creation and the existing notification workflow remains responsible for delivery.

## Safety scope

- No medical diagnosis, treatment recommendations, or medication changes.
- No direct emergency-services dispatch.
- SOS, unconfirmed fall, and existing High/Critical risk are prioritized for human review.
- The policy is intentionally deterministic and auditable; it does not claim to be an LLM or a newly trained model.
- Before production, verify auth/access behavior and connect the returned actions to the existing notification workflow only after end-to-end tests.

## Test

Run from `backend/`:

```bash
python -m pytest tests/test_agent_decision.py -q
```

The included tests cover the decision policy only; they do not replace the repository's full integration/browser tests.
