
from entity.employee import Employee
from entity.department import Department

department = Department(
    department_id=10,
    department_name="Information Technology",
    plant_id=1
)

employee1 = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    salary=45000
)

employee2 = Employee(
    employee_id=102,
    first_name="Arun",
    last_name="Sharma",
    email="arun@workhub.com",
    salary=55000
)

print("DEPARTMENT DETAILS")
print("--------------------")
department.display_details()

print("\nADDING EMPLOYEES")
department.add_employee(employee1)
department.add_employee(employee2)

print("Employee 1 Department ID:", employee1.department_id)
print("Employee 2 Department ID:", employee2.department_id)

print("\nUPDATED DEPARTMENT DETAILS")
department.display_details()

print("\nEMPLOYEE LIST")
for employee in department.employees:
    print(employee.employee_id, employee.first_name, employee.last_name)

print("\nDUPLICATE EMPLOYEE TEST")
try:
    department.add_employee(employee1)
except ValueError as error:
    print("Validation successful:", error)
