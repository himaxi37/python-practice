from fastapi import FastAPI
from employee_db import get_all_employees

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