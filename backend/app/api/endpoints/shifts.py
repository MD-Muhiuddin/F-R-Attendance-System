from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.shift import ShiftService
from app.schemas.shiftSchemas import ShiftCreate,ShiftUpdate,ShiftResponse


router = APIRouter()


# ===========  SHIFT MANAGEMENT =====================================

@router.get("/shifts", response_model=List[ShiftResponse])
async def list_shifts(db: Session = Depends(get_db)):
    return ShiftService.get_all_shifts(db)


@router.post("/shift", response_model=ShiftResponse, status_code=status.HTTP_201_CREATED)
async def create_new_shift(shift_data: ShiftCreate, db: Session = Depends(get_db)):
    return ShiftService.create_shift(db, shift_data)



@router.put("/{shift_id}", response_model=ShiftResponse)
async def update_shift_details(
    shift_id: int, 
    update_data: ShiftUpdate, 
    db: Session = Depends(get_db)
):
    return ShiftService.update_shift(db, shift_id, update_data)



@router.delete("/{shift_id}")
async def remove_shift(shift_id: int, db: Session = Depends(get_db)):
    ShiftService.delete_shift(db, shift_id)
    return {"status": "success", "message": "Shift deleted successfully"}