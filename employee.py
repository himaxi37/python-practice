class Employee:

    def __init__(self, emp_id, name, salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

    def increase_salary(self, percentage):
        increment = self.salary * percentage / 100
        self.salary=self.salary+increment
        

emp1=Employee(101,"Himaxi",50000)
emp1.display_details()
emp1.increase_salary(10)
print("After 10% increment:")
emp1.display_details()

emp2=Employee(201,"Rahul",60000)
emp2.display_details()
emp2.increase_salary(15)
print("After 15% increment:")
emp2.display_details()

