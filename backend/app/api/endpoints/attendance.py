
from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.attendance import AttendanceService
from app.schemas.attendanceShcemas import AttendanceResponse

router = APIRouter()


# ================= ATTENDANCE MANAGEMENT ==================


@router.get("/attendance_log_list", response_model=List[AttendanceResponse])
async def list_attendance_logs(db: Session = Depends(get_db)):
    """Fetch the history of all check-ins."""
    # Now this matches the function name in the service
    return AttendanceService.get_all_logs(db)



@router.delete("/{log_id}")
async def remove_log(log_id: int, db: Session = Depends(get_db)):
    """Delete a specific log entry."""
    AttendanceService.delete_log(db, log_id)
    return {"status": "success", "message": f"Log #{log_id} deleted"}



