import sqlite3

from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "employees.db"

def add_employee(emp_id, name, salary):
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO employees (emp_id, name, salary)
            VALUES (?, ?, ?)
        """, (emp_id, name, salary))

        conn.commit()

        return True

    except sqlite3.Error:
        if conn is not None:
            conn.rollback()

        return False

    finally:
        if conn is not None:
            conn.close()

print("Employee added successfully!")

def get_all_employees():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    conn.close()

    return employees

print("All Employees:")

employees = get_all_employees()

for employee in employees:
    print(employee)

def get_employee_by_id(emp_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE emp_id = ?",
        (emp_id,)
    )

    employee = cursor.fetchone()

    conn.close()

    return employee

employee = get_employee_by_id(107)

if employee:
    print("Employee Found:", employee)
else:
    print("Employee not found!")

def update_employee(emp_id, name, salary):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE employees
        SET name = ?, salary = ?
        WHERE emp_id = ?
    """, (name, salary, emp_id))

    conn.commit()

    conn.close()

def delete_employee(emp_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE emp_id = ?",
        (emp_id,)
    )

    deleted_count = cursor.rowcount

    conn.commit()
    
    conn.close()

    return deleted_count