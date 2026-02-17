from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base

class AttendanceLog(Base):
    __tablename__ = "attendance_logs"

    id = Column(Integer, primary_key=True, index=True)
    
    # Link to Employee (using the human-readable string ID we generated)
    employee_id = Column(String, ForeignKey("employees.employee_id"), nullable=False, index=True)
    
    # Timestamps - server_default=func.now() ensures DB-level time accuracy
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Logic results: 'Present', 'Late', 'Unknown'
    status = Column(String, nullable=False)
    
    # Distance: Storing the AI confidence score for SQA auditing/VAPT
    distance = Column(String, nullable=True) 

    # Relationship back to Employee
    employee = relationship("Employee", back_populates="logs")

    def __repr__(self):
        return f"<AttendanceLog(emp='{self.employee_id}', status='{self.status}', time='{self.timestamp}')>"