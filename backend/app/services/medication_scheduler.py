"""Pure medication schedule helpers. Records caregiver-entered instructions only."""
from datetime import date, datetime, time, timedelta
from typing import Iterable

def parse_hhmm(value: str) -> time:
    try: return datetime.strptime(value, "%H:%M").time()
    except (TypeError, ValueError) as exc: raise ValueError("time must use 24-hour HH:MM format") from exc

def is_active_on(schedule, day: date) -> bool:
    if schedule.get("start_date") and day < date.fromisoformat(schedule["start_date"]): return False
    if schedule.get("end_date") and day > date.fromisoformat(schedule["end_date"]): return False
    weekdays = schedule.get("weekdays")
    return not weekdays or day.isoweekday() in weekdays

def occurrence_at(schedule, day: date):
    return datetime.combine(day, parse_hhmm(schedule["time"])) if is_active_on(schedule, day) else None

def due_occurrences(schedules: Iterable[dict], day: date):
    rows=[]
    for item in schedules:
        at=occurrence_at(item, day)
        if at is not None: rows.append({"schedule_id": item["id"], "scheduled_at": at})
    return sorted(rows, key=lambda row: (row["scheduled_at"], row["schedule_id"]))

def occurrence_status(scheduled_at: datetime, current: datetime, recorded_status: str | None, grace_minutes: int=60) -> str:
    if recorded_status in {"taken", "skipped"}: return recorded_status
    if current > scheduled_at + timedelta(minutes=grace_minutes): return "missed"
    return "pending"
