from datetime import datetime, timedelta, time
from sqlalchemy.orm import Session
from fastapi import  HTTPException
from app.models.attendance import AttendanceLog

class AttendanceService:
    @staticmethod
    def process_attendance_rules(db: Session, employee, now: datetime, shift):
        """
        Pure business logic: Is this person on cooldown or late?
        """
        if not employee:
            return "❌ Not Recognized"

        # Rule extraction
        start_time = shift.start_time if shift else time(9, 0)
        grace = shift.grace_period_mins if shift else 15
        cooldown = shift.cooldown_mins if shift else 60

        # Cooldown check checking last detect logging time .
        last_log = db.query(AttendanceLog).filter(
            AttendanceLog.employee_id == employee.employee_id
        ).order_by(AttendanceLog.timestamp.desc()).first()
        
        if last_log and (now - last_log.timestamp) < timedelta(minutes=cooldown):
            return "⏳ Cooldown"

        # Late check & Save
        threshold = datetime.combine(now.date(), start_time) + timedelta(minutes=grace)
        status = "Late Logged" if now > threshold else "On-Time Logged"
        
        db.add(AttendanceLog(employee_id=employee.employee_id, timestamp=now, status=status))
        db.commit()
        return f"✅ {status}"
   
    @staticmethod
    def get_all_logs(db: Session): # Renamed to match the router call
        return db.query(AttendanceLog).order_by(AttendanceLog.timestamp.desc()).all()

    @staticmethod
    def delete_log(db: Session, log_id: int):
        log = db.query(AttendanceLog).filter(AttendanceLog.id == log_id).first()
        if not log:
            raise HTTPException(status_code=404, detail="Log not found")
        db.delete(log)
        db.commit()
        return True