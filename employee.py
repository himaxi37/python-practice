class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary
    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

emp=Employee(101,"Himaxi",50000)
emp.display_details()
