from fastapi import FastAPI, HTTPException
from employee_db import get_all_employees, get_employee_by_id

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Himaxi's Employee Management API"}

@app.get("/employees")
def read_employees():
    employees = get_all_employees()

    return {
        "total_employees": len(employees),
        "employees": [
            {
                "emp_id": emp[0],
                "name": emp[1],
                "salary": emp[2]
            }
            for emp in employees
        ]
    }


@app.get("/employees/{emp_id}")
def read_employee(emp_id: int):

    employee = get_employee_by_id(emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "emp_id": employee[0],
        "name": employee[1],
        "salary": employee[2]
    }