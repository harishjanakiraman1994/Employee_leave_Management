from fastapi import FastAPI  # type: ignore
import os
import sys
import importlib 

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from database import SessionLocal, engine, Base

import importlib
try:
    models = importlib.import_module("models")
except ImportError:
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "models",
        os.path.join(current_dir, "models.py")
    )
    models = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(models)

Employee = getattr(models, "Employee")
LeaveRequest = getattr(models, "LeaveRequest")
from datetime import datetime

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/employee")
def add_employee(emp: dict):

    db = SessionLocal()

    employee = Employee(
        name=emp["name"],
        email=emp["email"],
        department=emp["department"],
        manager=emp["manager"]
    )

    db.add(employee)
    db.commit()

    return {"message":"Employee Added"}

@app.get("/employees")
def get_employees():

    db = SessionLocal()

    return db.query(Employee).all()

@app.post("/apply_leave")
def apply_leave(data: dict):

    db = SessionLocal()

    leave = LeaveRequest(
        employee_id=data["employee_id"],
        start_date=data["start_date"],
        end_date=data["end_date"],
        reason=data["reason"],
        applied_on=str(datetime.now())
    )

    db.add(leave)
    db.commit()

    return {"message":"Leave Applied"}

@app.get("/leave_history")
def leave_history():

    db = SessionLocal()

    return db.query(LeaveRequest).all()

@app.put("/approve/{leave_id}")
def approve_leave(leave_id:int):

    db = SessionLocal()

    leave = db.query(
        LeaveRequest
    ).filter(
        LeaveRequest.id == leave_id
    ).first()

    leave.status="Approved"

    db.commit()

    return {"message":"Approved"}

@app.put("/reject/{leave_id}")
def reject_leave(leave_id:int):

    db = SessionLocal()

    leave = db.query(
        LeaveRequest
    ).filter(
        LeaveRequest.id == leave_id
    ).first()

    leave.status="Rejected"

    db.commit()

    return {"message":"Rejected"}
