from pydantic import BaseModel
from datetime import datetime, time




class AttendanceResponse(BaseModel):
    id: int
    employee_id: str
    timestamp: datetime
    status: str
    
    class Config:
        from_attributes = True