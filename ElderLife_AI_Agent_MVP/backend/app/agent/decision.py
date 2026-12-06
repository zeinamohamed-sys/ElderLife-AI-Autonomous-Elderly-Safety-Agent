"""Auditable, safety-first decision policy for the ElderLife agent.

This is a rule-based agent policy, not a medical diagnostic model. It consumes
existing risk signals and chooses from a small, explicit set of safe actions.
"""
from dataclasses import dataclass, asdict
from typing import Any

@dataclass(frozen=True)
class AgentDecision:
    action: str
    priority: str
    rationale: str
    requires_human: bool
    signals_used: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

def decide(signals: dict[str, Any], risk: dict[str, Any]) -> AgentDecision:
    """Select next action from existing signals/risk output; no diagnosis."""
    level = str(risk.get("level", "Low")).lower()
    fall = bool(signals.get("fall"))
    sos = bool(signals.get("sos"))
    answered = bool(signals.get("fall_answered"))
    delay = float(signals.get("checkin_delay_min") or 0)
    usual = signals.get("checkin_usual_min")
    activity_ratio = signals.get("activity_ratio")

    # Safety-first: emergency signals are never suppressed by routine context.
    if sos:
        action, priority, rationale, human = (
            "escalate_caregiver", "critical",
            "SOS is active; notify the assigned caregiver immediately.", True)
    elif fall and not answered:
        action, priority, rationale, human = (
            "request_wellbeing_check", "high",
            "A fall event has no subsequent OK confirmation; request a status check and follow the configured escalation policy.", True)
    elif level == "critical":
        action, priority, rationale, human = (
            "escalate_caregiver", "critical",
            "Existing risk engine marked the case Critical.", True)
    elif level == "high":
        action, priority, rationale, human = (
            "notify_caregiver", "high",
            "Existing risk engine marked the case High; caregiver review is recommended.", True)
    elif usual is not None and delay > max(30.0, float(usual) * 2.0) and activity_ratio is not None and float(activity_ratio) < 0.5:
        action, priority, rationale, human = (
            "request_wellbeing_check", "medium",
            "Check-in is unusually late relative to personal history and recent activity is below baseline.", False)
    else:
        action, priority, rationale, human = (
            "continue_monitoring", "low",
            "No high-priority signal in the available context; continue routine monitoring.", False)

    safe_signals = {k: signals.get(k) for k in (
        "checkin_delay_min", "checkin_responded", "checkin_usual_min",
        "activity_ratio", "fall", "fall_answered", "sos", "missed_reminders",
        "fall_conf", "age")}
    return AgentDecision(action, priority, rationale, human, safe_signals)
