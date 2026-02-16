from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List

from app.models.shift import ShiftConfiguration
from app.models.employee import Employee
from app.schemas.shiftSchemas import ShiftCreate, ShiftUpdate

class ShiftService:
    @staticmethod
    def get_all_shifts(db: Session) -> List[ShiftConfiguration]:
        return db.query(ShiftConfiguration).all()

    @staticmethod
    def get_shift_by_id(db: Session, shift_id: int) -> ShiftConfiguration:
        shift = db.query(ShiftConfiguration).filter(ShiftConfiguration.id == shift_id).first()
        if not shift:
            raise HTTPException(status_code=404, detail="Shift configuration not found")
        return shift

    @staticmethod
    def create_shift(db: Session, shift_data: ShiftCreate) -> ShiftConfiguration:
        new_shift = ShiftConfiguration(**shift_data.model_dump())
        db.add(new_shift)
        db.commit()
        db.refresh(new_shift)
        return new_shift

    @staticmethod
    def update_shift(db: Session, shift_id: int, update_data: ShiftUpdate) -> ShiftConfiguration:
        shift = ShiftService.get_shift_by_id(db, shift_id)
        
        # Dynamically update provided fields
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(shift, key, value)
            
        db.commit()
        db.refresh(shift)
        return shift

    @staticmethod
    def delete_shift(db: Session, shift_id: int) -> bool:
        shift = ShiftService.get_shift_by_id(db, shift_id)

        # SQA Safety Logic: Prevent orphaned employees
        assigned_count = db.query(Employee).filter(Employee.shift_id == shift_id).count()
        if assigned_count > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Cannot delete. {assigned_count} employee(s) are assigned to this shift."
            )

        try:
            db.delete(shift)
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=500, detail="Database error during shift deletion")