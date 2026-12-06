
from entity.employee import Employee

emp = Employee(
    employee_id=1,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    department_id=10,
    manager_id=2,
    hire_date="2026-01-15",
    salary=45000
)

print("EMPLOYEE DETAILS")
print("--------------------")
emp.display_details()

print("\nSALARY VALIDATION TEST")

try:
    emp.salary = -5000
except ValueError as e:
    print("Validation successful:", e)
