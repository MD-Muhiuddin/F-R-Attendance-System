from pydantic import BaseModel,Field
from typing import List, Optional
from datetime import datetime, time





class FaceRequest(BaseModel):
    image: str



# --- SUB-MODELS ---

class FaceBox(BaseModel):
    """Bounding box coordinates for drawing on the UI."""
    top: int
    right: int
    bottom: int
    left: int

class DetectionMetadata(BaseModel):
    """Technical metadata for diagnostics and UI rendering."""
    box: FaceBox
    detection_date: str = Field(..., example="2026-02-14")
    detection_time: str = Field(..., example="17:42:00")

class ShiftDetails(BaseModel):
    """Shift context for the detected employee."""
    shift_id: Optional[int] = None
    shift_name: str = "Default"
    start_time: str = "09:00:00"
    end_time: str = "17:00:00"
# --- MAIN MODELS ---

class FaceDetectionResult(BaseModel):
    full_name: str = "Unknown"
    employee_id: str = "Unknown"
    log_status: str
    confidence_score: float
    shift_info :ShiftDetails
    detection_metadata: DetectionMetadata
    
    
class FaceDetectResponse(BaseModel):
    """Final response schema for the /detect endpoint."""
    status: str = "success"
    detections: List[FaceDetectionResult]
    message: Optional[str] = None

    class Config:
        # Allows Pydantic to read data from SQLAlchemy objects if needed
        from_attributes = True
      
    