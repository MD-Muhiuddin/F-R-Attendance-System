from pydantic import BaseModel,Field
from typing import List, Optional
from datetime import datetime, time



class EnrollRequest(BaseModel):
    full_name: str
    image: Optional[str] = None 
    shift_id: int 

class EnrollResponse(BaseModel):
    status: str
    message: str
    employee_id: str
    assigned_shift: Optional[str] = None 