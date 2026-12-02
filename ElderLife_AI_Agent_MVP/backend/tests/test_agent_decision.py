from app.agent.decision import decide

def test_sos_has_highest_priority():
    d = decide({"sos": True, "fall": False}, {"level": "Low"})
    assert d.action == "escalate_caregiver"
    assert d.priority == "critical"
    assert d.requires_human is True

def test_unconfirmed_fall_requests_check():
    d = decide({"fall": True, "fall_answered": False}, {"level": "Medium"})
    assert d.action == "request_wellbeing_check"

def test_high_risk_notifies_caregiver():
    d = decide({"fall": False}, {"level": "High"})
    assert d.action == "notify_caregiver"

def test_low_risk_continues_monitoring():
    d = decide({"fall": False, "sos": False}, {"level": "Low"})
    assert d.action == "continue_monitoring"

def test_unusual_late_checkin_and_low_activity_prompts_check():
    signals = {"checkin_delay_min": 75, "checkin_usual_min": 10, "activity_ratio": 0.2}
    d = decide(signals, {"level": "Medium"})
    assert d.action == "request_wellbeing_check"
