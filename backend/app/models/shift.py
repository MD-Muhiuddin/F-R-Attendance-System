from sqlalchemy import Column, Integer, String, Time, Boolean, CheckConstraint
from sqlalchemy.orm import relationship  
from app.core.database import Base

class ShiftConfiguration(Base):
    __tablename__ = "shift_configurations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False) 
    start_time = Column(Time, nullable=False)        
    end_time = Column(Time, nullable=False)          
    grace_period_mins = Column(Integer, default=10, nullable= False)  
    cooldown_mins = Column(Integer, default=60)      
    is_active = Column(Boolean, default=True,index = True)

    # Relationship back to Employee
    employees = relationship("Employee", back_populates="shift")
    
    # Added a CheckConstraint to prevent negative time values
    __table_args__ = (
        CheckConstraint('grace_period_mins >= 0', name='check_grace_positive'),
        CheckConstraint('cooldown_mins >= 0', name='check_cooldown_positive'),
    )

    def __repr__(self):
        return f"<Shift(name='{self.name}', start='{self.start_time}', grace={self.grace_period_mins}m)>"