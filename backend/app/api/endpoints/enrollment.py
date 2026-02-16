from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.enrollment import EnrollmentService
from app.schemas.enrollmentSchemas import EnrollRequest,EnrollResponse


router = APIRouter()


# ==================ENROLLMENT (With Shift Assignment)===========================

@router.post("/enroll", response_model=EnrollResponse)
async def enroll(req: EnrollRequest, db: Session = Depends(get_db)):
    """
    API Entry point for employee enrollment.
    All logic is handled by the EnrollmentService.
    """
    # Simply call the service
    emp, shift_name = EnrollmentService.enroll_employee(
        db=db,
        full_name=req.full_name,
        image_b64=req.image,
        shift_id=req.shift_id
    )
    
    # Return the standardized response
    return {
        "status": "success", 
        "message": f"Successfully Enrolled {emp.full_name}", 
        "employee_id": emp.employee_id,
        "assigned_shift": shift_name 
    }
    
