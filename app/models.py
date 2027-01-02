from pydantic import BaseModel, Field


class EmployeeCreate(BaseModel):
    emp_id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=50)
    salary: int = Field(ge=0)


class EmployeeUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    salary: int = Field(ge=0)