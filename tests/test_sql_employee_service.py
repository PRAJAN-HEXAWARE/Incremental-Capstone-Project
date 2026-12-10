
from datetime import date
from uuid import uuid4

from dao.sql_employee_service import SQLEmployeeService
from entity.employee import Employee
from util.db_connection import DBConnection


connection = DBConnection.get_connection()
service = SQLEmployeeService(connection)

try:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*), MAX(EmployeeID)
        FROM dbo.Employee
    """)

    original_count, max_id = cursor.fetchone()

    test_id = (max_id or 0) + 10000
    test_email = f"test_{uuid4().hex[:12]}@workhub.com"

    cursor.close()

    print("TEST 1: CREATE EMPLOYEE")

    employee = Employee(
        employee_id=test_id,
        first_name="SQLTest",
        last_name="Employee",
        email=test_email,
        department_id=None,
        manager_id=None,
        hire_date=date(2026, 12, 10),
        salary=45000
    )

    created_id = service.add_employee(employee)

    assert created_id is not None
    print("Employee created with ID:", created_id)


    print("\nTEST 2: READ EMPLOYEE")

    fetched = service.get_employee_by_id(created_id)

    assert fetched is not None
    assert fetched.first_name == "SQLTest"
    assert fetched.email == test_email

    print("Employee fetched successfully")


    print("\nTEST 3: READ ALL EMPLOYEES")

    employees = service.get_all_employees()

    assert len(employees) == original_count + 1

    print("Total employees during test:", len(employees))


    print("\nTEST 4: UPDATE EMPLOYEE")

    updated_employee = Employee(
        employee_id=created_id,
        first_name="UpdatedSQLTest",
        last_name="Employee",
        email=test_email,
        department_id=None,
        manager_id=None,
        hire_date=date(2026, 12, 10),
        salary=55000
    )

    assert service.update_employee(updated_employee)

    fetched = service.get_employee_by_id(created_id)

    assert fetched.first_name == "UpdatedSQLTest"
    assert fetched.salary == 55000

    print("Employee updated successfully")


    print("\nTEST 5: DELETE EMPLOYEE")

    assert service.delete_employee(created_id)

    assert service.get_employee_by_id(created_id) is None

    print("Employee deleted successfully")


    print("\nTEST 6: VERIFY ORIGINAL EMPLOYEES")

    remaining = service.get_all_employees()

    assert len(remaining) == original_count

    print("Original employee count preserved:", len(remaining))


    print("\nALL SQL EMPLOYEE SERVICE TESTS PASSED")

finally:
    connection.rollback()
    connection.close()
    print("\nTest transaction rolled back and connection closed")
