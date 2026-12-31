import sqlite3

# Connect to database
conn = sqlite3.connect("employees.db")

# Create cursor
cursor = conn.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary INTEGER
)
""")

# Save changes
conn.commit()

print("Employees table created successfully!")

cursor.execute("""
INSERT OR IGNORE INTO employees (emp_id, name, salary)
VALUES (101, 'Himaxi', 50000)
""")

cursor.execute("""
INSERT OR IGNORE INTO employees (emp_id, name, salary)
VALUES (102, 'Rahul', 60000)
""")

cursor.execute("""
INSERT OR IGNORE INTO employees (emp_id, name, salary)
VALUES (103, 'Priya', 45000)
""")

conn.commit()

print("Employee records inserted successfully!")

cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

for employee in employees:
    print(employee)

print("******************************************************")

cursor.execute("""
UPDATE employees
SET salary = 70000
WHERE emp_id = 102
""")

conn.commit()

print("Salary updated successfully!")

cursor.execute("SELECT * FROM employees WHERE emp_id = 102")

print(cursor.fetchone())

print("******************************************************")

cursor.execute("""
DELETE FROM employees
WHERE emp_id = 103
""")

conn.commit()

print("Employee deleted successfully!")

cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

for employee in employees:
    print(employee)

print("******************************************************")

employees = [
    (104, "Amit", 55000),
    (105, "Sneha", 75000),
    (106, "Karan", 40000)
]

cursor.executemany("""
INSERT OR IGNORE INTO employees (emp_id, name, salary)
VALUES (?, ?, ?)
""", employees)

conn.commit()

print("Multiple employees inserted successfully!")

cursor.execute("SELECT * FROM employees")

emp = cursor.fetchall()

for e in emp:
    print(e)

print("******************************************************")

cursor.execute("SELECT * FROM employees WHERE salary > 50000")

print(cursor.fetchall())

print("******************************************************")

cursor.execute("SELECT * FROM employees ORDER BY salary DESC")

print(cursor.fetchall())

print("******************************************************")

cursor.execute("SELECT MAX(salary) FROM employees")

print(cursor.fetchall())

print("******************************************************")

cursor.execute("SELECT COUNT(*) FROM employees")

print(cursor.fetchall())

print("******************************************************")

# Close connection
conn.close()