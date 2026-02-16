from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.employee import EmployeeService
from app.schemas.employeeSchemas import EmployeeResponse,RenameSuccess,UpdateEmployeeRequest,EmployeeRenameRequest


router = APIRouter()

#============== Employee Management ========================



@router.get("/employees", response_model=List[EmployeeResponse])
async def list_employees(db: Session = Depends(get_db)):
    return EmployeeService.get_all_employees(db)



@router.put("/{employee_id}/rename", response_model=RenameSuccess)
async def rename(employee_id: str, req: UpdateEmployeeRequest, db: Session = Depends(get_db)):
    emp = EmployeeService.rename_employee(db, employee_id, req.full_name)
    return {
        "status": "success",
        "message": "Name updated successfully",
        "updated_name": emp.full_name
    }



@router.put("/{employee_id}/re-enroll")
async def re_enroll(employee_id: str, req: EmployeeRenameRequest, db: Session = Depends(get_db)):
    emp = EmployeeService.re_enroll_face(db, employee_id, req.image)
    return {
        "status": "success", 
        "message": f"Biometrics updated for {emp.full_name}"
    }



@router.put("/{employee_id}/shift_update")
async def move_shift(employee_id: str, new_shift_id: int, db: Session = Depends(get_db)):
    emp = EmployeeService.update_shift(db, employee_id, new_shift_id)
    return {
        "status": "success", 
        "message": f"Moved {emp.full_name} to Shift ID {new_shift_id}"
    }



@router.delete("/{employee_id}", status_code=status.HTTP_200_OK)
async def remove_employee(employee_id: str, db: Session = Depends(get_db)):
    EmployeeService.delete_employee(db, employee_id)
    return {"status": "success", "message": "Employee deleted"}



