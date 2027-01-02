from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from employee_db import (
    get_all_employees,
    get_employee_by_id,
    add_employee,
    update_employee,
    delete_employee
)


class EmployeeCreate(BaseModel):
    emp_id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=50)
    salary: int = Field(ge=0)


class EmployeeUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    salary: int = Field(ge=0)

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


@app.post("/employees", status_code=201)
def create_employee(employee: EmployeeCreate):

    existing_employee = get_employee_by_id(employee.emp_id)

    if existing_employee is not None:
        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )

    success = add_employee(
    employee.emp_id,
    employee.name,
    employee.salary
    )

    if not success:
        raise HTTPException(
            status_code=500,
            detail="Unable to save employee. Please try again later."
        )

    return {
        "message": "Employee added successfully",
        "employee": employee
    }


@app.put("/employees/{emp_id}")
def update_employee_details(emp_id: int, employee: EmployeeUpdate):

    existing_employee = get_employee_by_id(emp_id)

    if existing_employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    update_employee(
        emp_id,
        employee.name,
        employee.salary
    )

    return {
        "message": "Employee updated successfully",
        "employee": {
            "emp_id": emp_id,
            "name": employee.name,
            "salary": employee.salary
        }
    }


@app.delete("/employees/{emp_id}")
def remove_employee(emp_id: int):

    deleted_count = delete_employee(emp_id)

    if deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully",
        "emp_id": emp_id
    }

