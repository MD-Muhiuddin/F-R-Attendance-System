import pandas as pd
import io
import pytz
from datetime import datetime, timedelta, time
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from fastapi import  HTTPException
from app.models.attendance import AttendanceLog

class AttendanceService:
    
   @staticmethod
   def get_local_time():
        # 1. Get the current Global Time (UTC)
        utc_now = datetime.now(pytz.utc)
        
        # 2. Convert to your specific location
        # For you: 'Asia/Dhaka'
        local_tz = pytz.timezone('Asia/Dhaka')
        return utc_now.astimezone(local_tz)
     
   @staticmethod
   def process_attendance_rules(db: Session, employee, now: datetime, shift):
        
        if not employee:
            return "❌ employee Not Recognized"

        # 1. Get Synchronized Local Time
        local_now = AttendanceService.get_local_time()
        dhaka_tz = pytz.timezone('Asia/Dhaka')

        # 2. Rule extraction
        start_time = shift.start_time if shift else time(9, 0)
        grace = shift.grace_period_mins if (shift and shift.grace_period_mins is not None) else 15
        cooldown = shift.cooldown_mins if (shift and shift.cooldown_mins is not None) else 60

        #3 Cooldown check with Countdown(log will be consider after cooldown period)
        last_log = db.query(AttendanceLog).filter(
            AttendanceLog.employee_id == employee.employee_id
        ).order_by(AttendanceLog.timestamp.desc()).first()
 
        
        if last_log:
            # Ensure last_log.timestamp is timezone-aware for comparison
            last_timestamp = last_log.timestamp
            if last_timestamp.tzinfo is None:
                last_timestamp = dhaka_tz.localize(last_timestamp)
            
            diff = local_now - last_timestamp
            remaining = timedelta(minutes=cooldown) - diff
            
            if diff < timedelta(minutes=cooldown):
                # Calculate remaining minutes and seconds for the user
                mins, secs = divmod(remaining.seconds, 60)
                return f"⏳ Cooldown: Wait {mins}m {secs}s"

        # 4. Late Check Logic
        # We combine date and time, then EXPLICITLY localize it to Dhaka
        threshold_naive = datetime.combine(local_now.date(), start_time)
        threshold = dhaka_tz.localize(threshold_naive) + timedelta(minutes=grace)
        
        # print(f"Now: {local_now} | Threshold: {threshold}")
        
        status = "Late Logged" if local_now > threshold else "On-Time Logged"
        
        # 5. Save to DB
        new_log = AttendanceLog(
            employee_id=employee.employee_id, 
            timestamp=local_now, 
            status=status
        )
        db.add(new_log)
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
      
   @staticmethod
   def generate_attendance_csv(db: Session, report_type: str, 
            year: int, month: int = None, week: int = None):
        """
        Generates CSV while ensuring timestamps are readable in local time.
        """
        query = db.query(
            AttendanceLog.employee_id,
            func.date(AttendanceLog.timestamp).label("date"),
            func.min(AttendanceLog.timestamp).label("punch_in"),
            func.max(AttendanceLog.timestamp).label("punch_out")
        ).filter(extract('year', AttendanceLog.timestamp) == year)

        if report_type == "weekly" and week:
            query = query.filter(extract('week', AttendanceLog.timestamp) == week)
        elif report_type == "monthly" and month:
            query = query.filter(extract('month', AttendanceLog.timestamp) == month)

        results = query.group_by(AttendanceLog.employee_id, "date").all()
        
        if not results:
            return None

        df = pd.DataFrame([row._asdict() for row in results])
        
        # SQA Fix: Ensure duration handles 'naive' vs 'aware' datetimes correctly
        df['punch_in'] = pd.to_datetime(df['punch_in'])
        df['punch_out'] = pd.to_datetime(df['punch_out'])
        
        df['total_hours'] = (df['punch_out'] - df['punch_in']).dt.total_seconds() / 3600
        df['total_hours'] = df['total_hours'].round(2)

        # Clean up timestamps for the CSV (removing timezone offset for easier reading)
        df['punch_in'] = df['punch_in'].dt.strftime('%H:%M:%S')
        df['punch_out'] = df['punch_out'].dt.strftime('%H:%M:%S')

        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)
        return output.getvalue()