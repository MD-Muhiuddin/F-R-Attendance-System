from sqlalchemy import Column, Integer, String, ForeignKey, PickleType, DateTime, func
from datetime import datetime
from app.core.database import Base
from sqlalchemy.orm import relationship

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String, unique=True, index=True)
    full_name = Column(String, index=True) 
    face_encoding = Column(PickleType,nullable = False) 
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    logs = relationship("AttendanceLog", back_populates="employee", cascade="all, delete")
    
    # Linked Shift (Ensure the ForeignKey matches shift_configurations.__tablename__)
    shift_id = Column(Integer, ForeignKey("shift_configurations.id"), nullable=False)
    shift = relationship("ShiftConfiguration", back_populates="employees")

    