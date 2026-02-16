from pydantic import BaseModel,Field
from typing import List, Optional
from datetime import datetime, time


# --- SHIFT SCHEMAS ---
# 1. Base Schema: Defines the "source of truth" for fields
class ShiftBase(BaseModel):
    name: str = Field(..., example="Morning Shift")
    start_time: time = Field(..., example="09:00:00")
    end_time: time = Field(..., example="17:00:00")
    grace_period_mins: int = Field(default=15, description="Minutes allowed after start_time")
    cooldown_mins: int = Field(default=60, description="Minutes to wait before next scan")

# 2. Create Schema: Used for POST requests
class ShiftCreate(ShiftBase):
    pass

# 3. Update Schema: Used for PATCH requests (All fields optional)
class ShiftUpdate(BaseModel):
    name: Optional[str] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    grace_period_mins: Optional[int] = None
    cooldown_mins: Optional[int] = None

# 4. Out Schema: Used for API Responses (Includes the ID)
class ShiftResponse(ShiftBase):
    id: int

    class Config:
        from_attributes = True # Critical for SQLAlchemy compatibility
        
        
    
