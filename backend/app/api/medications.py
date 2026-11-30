"""Caregiver-managed medication schedules. This records, never prescribes, doses."""
import json
from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from app.db.database import get_db, now
from app.db.models import MedicationSchedule, MedicationDoseLog
from app.schemas import NewMedicationSchedule, MedicationDoseStatus
from app.security import current_user
from app.services.people import person
from app.services.medication_scheduler import due_occurrences, occurrence_status
router=APIRouter()

def out(row):
 return {"id":row.id,"elderly_id":row.elderly_id,"name":row.name,"instructions":row.instructions or "","time":row.time,"weekdays":json.loads(row.weekdays or "[]"),"start_date":row.start_date,"end_date":row.end_date,"active":bool(row.active)}

@router.get("/elderly/{eid}/medications")
def list_medications(eid:int, day:str|None=None, db=Depends(get_db), u=Depends(current_user)):
 person(db,u,eid)
 try: target=date.fromisoformat(day) if day else now().date()
 except ValueError: raise HTTPException(400,"Date must use YYYY-MM-DD format")
 schedules=db.query(MedicationSchedule).filter_by(elderly_id=eid,active=1).all()
 logs=db.query(MedicationDoseLog).filter(MedicationDoseLog.elderly_id==eid).all()
 by_key={(x.schedule_id,x.scheduled_at.date()):x for x in logs}
 result=[]
 for occ in due_occurrences([out(x) for x in schedules],target):
  row=next(x for x in schedules if x.id==occ["schedule_id"]); log=by_key.get((row.id,target))
  status=occurrence_status(occ["scheduled_at"],now(),log.status if log else None)
  result.append({**out(row),"scheduled_at":occ["scheduled_at"].isoformat(),"dose_log_id":log.id if log else None,"status":status,"recorded_at":log.recorded_at.isoformat() if log and log.recorded_at else None})
 return result

@router.post("/elderly/{eid}/medications")
def create_medication(eid:int, body:NewMedicationSchedule, db=Depends(get_db), u=Depends(current_user)):
 person(db,u,eid)
 if body.start_date and body.end_date and body.end_date<body.start_date: raise HTTPException(422,"End date must be on or after start date")
 row=MedicationSchedule(elderly_id=eid,name=body.name.strip(),instructions=body.instructions.strip(),time=body.time,weekdays=json.dumps(sorted(set(body.weekdays))),start_date=body.start_date,end_date=body.end_date,active=1)
 db.add(row); db.commit(); db.refresh(row); return out(row)

@router.patch("/medications/{mid}")
def update_medication(mid:int, body:NewMedicationSchedule, db=Depends(get_db), u=Depends(current_user)):
 row=db.get(MedicationSchedule,mid)
 if not row or not row.active: raise HTTPException(404,"Medication schedule not found")
 person(db,u,row.elderly_id)
 if body.start_date and body.end_date and body.end_date<body.start_date: raise HTTPException(422,"End date must be on or after start date")
 for key,value in body.model_dump().items(): setattr(row,key,json.dumps(sorted(set(value))) if key=="weekdays" else value)
 row.name=row.name.strip(); row.instructions=row.instructions.strip(); db.commit(); db.refresh(row); return out(row)

@router.delete("/medications/{mid}")
def delete_medication(mid:int, db=Depends(get_db), u=Depends(current_user)):
 row=db.get(MedicationSchedule,mid)
 if not row or not row.active: raise HTTPException(404,"Medication schedule not found")
 person(db,u,row.elderly_id); row.active=0; db.commit(); return {"ok":True}

@router.post("/medications/{mid}/dose")
def record_dose(mid:int, body:MedicationDoseStatus, day:str|None=None, db=Depends(get_db), u=Depends(current_user)):
 row=db.get(MedicationSchedule,mid)
 if not row or not row.active: raise HTTPException(404,"Medication schedule not found")
 person(db,u,row.elderly_id)
 try: target=date.fromisoformat(day) if day else now().date()
 except ValueError: raise HTTPException(400,"Date must use YYYY-MM-DD format")
 occ=due_occurrences([out(row)],target)
 if not occ: raise HTTPException(409,"No dose is scheduled for this date")
 at=occ[0]["scheduled_at"]
 log=db.query(MedicationDoseLog).filter_by(schedule_id=mid,scheduled_at=at).first()
 if not log: log=MedicationDoseLog(schedule_id=mid,elderly_id=row.elderly_id,scheduled_at=at); db.add(log)
 log.status=body.status; log.recorded_at=now(); log.recorded_by=getattr(u,"username",None)
 db.commit(); db.refresh(log)
 return {"id":log.id,"schedule_id":mid,"scheduled_at":log.scheduled_at.isoformat(),"status":log.status,"recorded_at":log.recorded_at.isoformat()}
