from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.employee import Employee
from app.models.shift import ShiftConfiguration
from app.services.detect import DetectionService
from app.services.attendance import AttendanceService
from app.schemas.faceSchemas import FaceRequest,FaceDetectResponse


router = APIRouter()


# ========================DETECTION & ATTENDANCE ROUTE ================================



@router.post("/detect", response_model=FaceDetectResponse)
async def detect_and_log(req: FaceRequest, db: Session = Depends(get_db)):
    # 1. Prepare context
    known_employees = db.query(Employee).all()
    # Create a lookup dictionary for shifts for O(1) access
    all_shifts = {s.id: s for s in db.query(ShiftConfiguration).all()}
    now = AttendanceService.get_local_time()
    
    # 2. CALL DETECTION SERVICE (Technical Phase)
    raw_detections, error = DetectionService.analyze_frame(req.image, known_employees)
    if error: raise HTTPException(status_code=400, detail=error)

    final_results = []

    # 3. CALL ATTENDANCE SERVICE (Business Phase)
    for item in raw_detections:
        emp = item["employee"]
        
        # Safe lookup for shift
        shift = all_shifts.get(emp.shift_id) if emp else None
        
        # Process logic (Late/On-Time/Cooldown)
        log_status = AttendanceService.process_attendance_rules(db, emp, now, shift)


        # Prepare Shift Data
        # We handle cases where shift might be None (Unknown user or no shift assigned)
        shift_data = {
            "shift_id": shift.id if shift else None,
            "shift_name": shift.name if shift else "No Shift",
            "start_time": str(shift.start_time) if shift else "09:00:00",
            "end_time": str(shift.end_time) if shift else "17:00:00"
        }
        
        
        final_results.append({
            "full_name": emp.full_name if emp else "Unknown",
            "employee_id": emp.employee_id if emp else "Unknown",
            "log_status": log_status,
            "confidence_score": round(1.0 - item["distance"], 2),
            
            # Populate the new Schema field
            "shift_info": shift_data,

            "detection_metadata": {
                "box": item["box"],
                "detection_date": now.strftime("%Y-%m-%d"),
                "detection_time": now.strftime("%H:%M:%S")
            }
        })

    return {"status": "success", "detections": final_results}

