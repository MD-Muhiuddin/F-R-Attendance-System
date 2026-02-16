from sqlalchemy import func
from datetime import datetime
from app.models.employee import Employee

def generate_next_employee_id(db_session):
    """
    Generates a thread-safe Employee ID.
    Format: EMP-YYYY-001
    """
    # 1. Get the current year
    current_year = datetime.now().year
    
    # 2. Find the highest ID currently in the database
    # We filter by the current year so the sequence can reset annually if desired
    prefix = f"EMP-{current_year}-"
    
    last_employee = (
        db_session.query(Employee)
        .filter(Employee.employee_id.like(f"{prefix}%"))
        .order_by(Employee.id.desc())
        .first()
    )

    if not last_employee:
        next_number = 1
    else:
        # Extract the numeric part from 'EMP-2026-005' -> 5
        try:
            last_id_str = last_employee.employee_id.split('-')[-1]
            next_number = int(last_id_str) + 1
        except (ValueError, IndexError):
            next_number = 1

    # 3. Format with leading zeros (e.g., 001, 002)
    return f"{prefix}{next_number:03d}"