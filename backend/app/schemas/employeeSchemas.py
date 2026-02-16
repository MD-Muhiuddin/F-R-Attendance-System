from pydantic import BaseModel,Field
from typing import List, Optional
from datetime import datetime, time


class EmployeeRenameRequest(BaseModel):
    image: str
    
class EmployeeResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    created_at: datetime
    shift_id: int  

    class Config:
        from_attributes = True

class UpdateEmployeeRequest(BaseModel):
    full_name: Optional[str] = None

    class Config:
        from_attributes = True

# NEW: Minimalist Response Schema
class RenameSuccess(BaseModel):
    status: str
    message: str
    updated_name : str
