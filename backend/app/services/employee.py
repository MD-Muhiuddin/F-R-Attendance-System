from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

from app.models.employee import Employee
from app.services.ai_service import AIService

class EmployeeService:
    @staticmethod
    def get_all_employees(db: Session) -> List[Employee]:
        return db.query(Employee).order_by(Employee.employee_id.asc()).all()

    @staticmethod
    def get_employee_by_id(db: Session, employee_id: str) -> Employee:
        emp = db.query(Employee).filter(Employee.employee_id == employee_id).first()
        if not emp:
            raise HTTPException(status_code=404, detail="Employee not found")
        return emp

    @staticmethod
    def rename_employee(db: Session, employee_id: str, new_name: str) -> Employee:
        emp = EmployeeService.get_employee_by_id(db, employee_id)
        emp.full_name = new_name
        db.commit()
        db.refresh(emp)
        return emp

    @staticmethod
    def re_enroll_face(db: Session, employee_id: str, image_b64: str) -> Employee:
        emp = EmployeeService.get_employee_by_id(db, employee_id)

        # AI Processing
        img = AIService.decode_image(image_b64)
        new_encoding = AIService.get_face_encoding(img)
        
        if not new_encoding:
            raise HTTPException(status_code=400, detail="No face found in the new image")

        # Update Biometrics
        emp.face_encoding = new_encoding
        db.commit()
        db.refresh(emp)
        return emp

    @staticmethod
    def update_shift(db: Session, employee_id: str, new_shift_id: int) -> Employee:
        emp = EmployeeService.get_employee_by_id(db, employee_id)
        # Shift existence should be checked here or in a ShiftService
        emp.shift_id = new_shift_id
        db.commit()
        db.refresh(emp)
        return emp

    @staticmethod
    def delete_employee(db: Session, employee_id: str) -> bool:
        emp = EmployeeService.get_employee_by_id(db, employee_id)
        db.delete(emp)
        db.commit()
        return True