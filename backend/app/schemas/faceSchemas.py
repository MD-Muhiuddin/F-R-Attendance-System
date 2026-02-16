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

# --- MAIN MODELS ---

class FaceDetectionResult(BaseModel):
    full_name: str = "Unknown"
    employee_id: str = "Unknown"
    log_status: str
    confidence_score: float
    detection_metadata: DetectionMetadata
    
    
class FaceDetectResponse(BaseModel):
    """Final response schema for the /detect endpoint."""
    status: str = "success"
    detections: List[FaceDetectionResult]
    message: Optional[str] = None

    class Config:
        # Allows Pydantic to read data from SQLAlchemy objects if needed
        from_attributes = True
        # json_schema_extra = {
        #     "example": {
        #         "status": "success",
        #         "detections": [
        #             {
        #                 "full_name": "MD Muhiuddin",
        #                 "employee_id": "EMP-2026-001",
        #                 "log_status": "✅ On-Time Logged",
        #                 "confidence_score": 0.92,
        #                 "detection_metadata": {
        #                     "box": {"top": 100, "right": 400, "bottom": 300, "left": 200},
        #                     "detection_date": "2026-02-14",
        #                     "detection_time": "17:42:00"
        #                 }
        #             }
        #         ]
        #     }
        # }
        
        
class DetectionResult(BaseModel):
    full_name: str
    employee_id: str  
    log_status: str # Added to show "Late/On-Time/Cooldown"
    server_time: str 
    match: Optional[bool] = None
    box: Optional[list] = None
    distance: Optional[float] = None