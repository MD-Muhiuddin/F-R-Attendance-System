from fastapi import APIRouter
from app.api.endpoints import enrollment, detection,employees,attendance,shifts

api_router = APIRouter()

api_router.include_router(enrollment.router, prefix="/enrollment", tags=["Enrollment"])
api_router.include_router(detection.router, prefix="/detection", tags=["AI Detection"])
api_router.include_router(employees.router, prefix="/employees", tags=["Employee Management"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["Attendance Logs"])
api_router.include_router(shifts.router, prefix="/shifts", tags=["Shift Management"])