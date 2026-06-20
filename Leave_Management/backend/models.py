from sqlalchemy import Column, Integer, String, ForeignKey  # type: ignore[import]
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    department = Column(String)
    manager = Column(String)

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer,
                         ForeignKey("employees.id"))

    start_date = Column(String)
    end_date = Column(String)
    reason = Column(String)
    status = Column(String,
                    default="Pending")
    applied_on = Column(String)
