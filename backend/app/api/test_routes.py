# from fastapi import APIRouter, Depends, HTTPException,status
# from sqlalchemy.orm import Session
# from datetime import datetime
# from typing import List

# from app.core.database import get_db
# from app.models.employee import Employee
# from app.models.shift import ShiftConfiguration


# router = APIRouter()


# # ==================ENROLLMENT (With Shift Assignment)===========================

# from app.services.enrollment import EnrollmentService
# from app.schemas.enrollmentShemas import EnrollRequest,EnrollResponse

# @router.post("/enroll", response_model=EnrollResponse)
# async def enroll(req: EnrollRequest, db: Session = Depends(get_db)):
#     """
#     API Entry point for employee enrollment.
#     All logic is handled by the EnrollmentService.
#     """
#     # Simply call the service
#     emp, shift_name = EnrollmentService.enroll_employee(
#         db=db,
#         full_name=req.full_name,
#         image_b64=req.image,
#         shift_id=req.shift_id
#     )
    
#     # Return the standardized response
#     return {
#         "status": "success", 
#         "message": f"Successfully Enrolled {emp.full_name}", 
#         "employee_id": emp.employee_id,
#         "assigned_shift": shift_name 
#     }
    

# # ========================DETECTION & ATTENDANCE ROUTE ================================

# from app.services.detect import DetectionService
# from app.services.attendance import AttendanceService
# from app.schemas.faceShemas import FaceRequest,FaceDetectResponse

# @router.post("/detect", response_model=FaceDetectResponse)
# async def detect_and_log(req: FaceRequest, db: Session = Depends(get_db)):
#     # 1. Prepare context
#     known_employees = db.query(Employee).all()
#     all_shifts = {s.id: s for s in db.query(ShiftConfiguration).all()}
#     now = datetime.now()
    
#     # 2. CALL DETECTION SERVICE (Technical Phase)
#     raw_detections, error = DetectionService.analyze_frame(req.image, known_employees)
#     if error: raise HTTPException(status_code=400, detail=error)

#     final_results = []

#     # 3. CALL ATTENDANCE SERVICE (Business Phase)
#     for item in raw_detections:
#         emp = item["employee"]
#         shift = all_shifts.get(emp.shift_id) if emp else None
        
#         log_status = AttendanceService.process_attendance_rules(db, emp, now, shift)

#         final_results.append({
#             "full_name": emp.full_name if emp else "Unknown",
#             "employee_id": emp.employee_id if emp else "Unknown",
#             "log_status": log_status,
#             "confidence_score": round(1.0 - item["distance"], 2),
#             "detection_metadata": {
#                 "box": item["box"],
#                 "detection_date": now.strftime("%Y-%m-%d"),
#                 "detection_time": now.strftime("%H:%M:%S")
#             }
#         })

#     return {"status": "success", "detections": final_results}



# #============== Employee Management ========================

# from app.services.employee import EmployeeService
# from app.schemas.employeeShemas import EmployeeResponse,RenameSuccess,UpdateEmployeeRequest

# @router.get("/employees", response_model=List[EmployeeResponse])
# async def list_employees(db: Session = Depends(get_db)):
#     return EmployeeService.get_all_employees(db)



# @router.put("/employee/{employee_id}/rename", response_model=RenameSuccess)
# async def rename(employee_id: str, req: UpdateEmployeeRequest, db: Session = Depends(get_db)):
#     emp = EmployeeService.rename_employee(db, employee_id, req.full_name)
#     return {
#         "status": "success",
#         "message": "Name updated successfully",
#         "updated_name": emp.full_name
#     }



# @router.put("/employee/{employee_id}/re-enroll")
# async def re_enroll(employee_id: str, req: FaceRequest, db: Session = Depends(get_db)):
#     emp = EmployeeService.re_enroll_face(db, employee_id, req.image)
#     return {
#         "status": "success", 
#         "message": f"Biometrics updated for {emp.full_name}"
#     }



# @router.put("/employee/{employee_id}/shift_update")
# async def move_shift(employee_id: str, new_shift_id: int, db: Session = Depends(get_db)):
#     emp = EmployeeService.update_shift(db, employee_id, new_shift_id)
#     return {
#         "status": "success", 
#         "message": f"Moved {emp.full_name} to Shift ID {new_shift_id}"
#     }



# @router.delete("/{employee_id}", status_code=status.HTTP_200_OK)
# async def remove_employee(employee_id: str, db: Session = Depends(get_db)):
#     EmployeeService.delete_employee(db, employee_id)
#     return {"status": "success", "message": "Employee deleted"}




# # ================= ATTENDANCE MANAGEMENT ==================
# from app.schemas.attendanceShemas import AttendanceResponse

# @router.get("/attendance_log_list", response_model=List[AttendanceResponse])
# async def list_attendance_logs(db: Session = Depends(get_db)):
#     """Fetch the history of all check-ins."""
#     # Now this matches the function name in the service
#     return AttendanceService.get_all_logs(db)



# @router.delete("/attendance/{log_id}")
# async def remove_log(log_id: int, db: Session = Depends(get_db)):
#     """Delete a specific log entry."""
#     AttendanceService.delete_log(db, log_id)
#     return {"status": "success", "message": f"Log #{log_id} deleted"}




# # ===========  SHIFT MANAGEMENT =====================================
# from app.services.shift import ShiftService
# from app.schemas.shiftShemas import ShiftCreate,ShiftUpdate,ShiftResponse

# @router.get("/shifts", response_model=List[ShiftResponse])
# async def list_shifts(db: Session = Depends(get_db)):
#     return ShiftService.get_all_shifts(db)


# @router.post("/shift", response_model=ShiftResponse, status_code=status.HTTP_201_CREATED)
# async def create_new_shift(shift_data: ShiftCreate, db: Session = Depends(get_db)):
#     return ShiftService.create_shift(db, shift_data)



# @router.put("/shift/{shift_id}", response_model=ShiftResponse)
# async def update_shift_details(
#     shift_id: int, 
#     update_data: ShiftUpdate, 
#     db: Session = Depends(get_db)
# ):
#     return ShiftService.update_shift(db, shift_id, update_data)



# @router.delete("/shift/{shift_id}")
# async def remove_shift(shift_id: int, db: Session = Depends(get_db)):
#     ShiftService.delete_shift(db, shift_id)
#     return {"status": "success", "message": "Shift deleted successfully"}