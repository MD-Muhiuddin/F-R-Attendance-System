from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.employee import Employee
from app.models.shift import ShiftConfiguration
from app.services.ai_service import AIService
from app.services.id_generator import generate_next_employee_id

class EnrollmentService:
    @staticmethod
    def enroll_employee(db: Session, full_name: str, image_b64: str, shift_id: int):
        # 1. Validation: Does the shift exist?
        shift = db.query(ShiftConfiguration).filter(ShiftConfiguration.id == shift_id).first()
        if not shift:
            raise HTTPException(status_code=404, detail=f"Shift ID {shift_id} not found.")

        # 2. AI Processing
        img = AIService.decode_image(image_b64)
        if img is None:
             raise HTTPException(status_code=400, detail="Invalid Image: Could not decode base64.")
             
        new_encoding = AIService.get_face_encoding(img)
        if not new_encoding:
            raise HTTPException(status_code=400, detail="Biometric Error: No face detected.")

        # 3. Deduplication (Security Check)
        all_employees = db.query(Employee).all() 
        match_found, _ = AIService.find_match(new_encoding, all_employees)
        if match_found:
             raise HTTPException(status_code=400, detail=f"Conflict: Face already enrolled as {match_found.full_name}")

        # 4. Atomic Save & ID Generation
        try:
            new_emp_id = generate_next_employee_id(db)
            emp = Employee(
                employee_id=new_emp_id, 
                full_name=full_name, 
                face_encoding=new_encoding,
                shift_id=shift_id
            )
            db.add(emp)
            db.commit()
            db.refresh(emp)
            return emp, shift.name
        except Exception as e:
            db.rollback()
            # As an ethical hacker, we log the real error internally but hide it from the user
            print(f"CRITICAL DB ERROR: {e}") 
            raise HTTPException(status_code=500, detail="Database error during enrollment.")