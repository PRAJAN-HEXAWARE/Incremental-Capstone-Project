
from dao.employee_service import EmployeeService
from entity.employee import Employee
from exception.custom_exceptions import (
    CircularReportingError,
    EmployeeNotFoundError
)


service = EmployeeService()


employee1 = Employee(
    employee_id=1,
    first_name="Arun",
    email="arun@workhub.com",
    salary=80000
)

employee2 = Employee(
    employee_id=2,
    first_name="Rahul",
    email="rahul@workhub.com",
    salary=50000
)

employee3 = Employee(
    employee_id=3,
    first_name="Priya",
    email="priya@workhub.com",
    salary=45000
)



print("TEST 1: ADD EMPLOYEES")

for employee in [employee1, employee2, employee3]:
    assert service.add_employee(employee)

assert len(service.get_all_employees()) == 3
print("Three employees added successfully")


print("\nTEST 2: CREATE REPORTING HIERARCHY")

assert service.assign_manager(2, 1)
assert service.assign_manager(3, 2)

assert employee2.manager_id == 1
assert employee3.manager_id == 2

print("Arun -> Rahul -> Priya")


print("\nTEST 3: PREVENT CIRCULAR REPORTING")

try:
    service.assign_manager(1, 3)
except CircularReportingError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Circular reporting accepted")

assert employee1.manager_id is None


print("\nTEST 4: PREVENT SELF-MANAGEMENT")

try:
    service.assign_manager(2, 2)
except CircularReportingError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Self-management accepted")


print("\nTEST 5: INVALID MANAGER")

try:
    service.assign_manager(3, 999)
except EmployeeNotFoundError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Invalid manager accepted")


print("\nTEST 6: DIRECT REPORTS")

reports = service.get_direct_reports(1)

assert len(reports) == 1
assert reports[0].employee_id == 2

print("Arun's Direct Reports:", len(reports))


print("\nTEST 7: REMOVE MANAGER ASSIGNMENT")

assert service.assign_manager(3, None)

assert employee3.manager_id is None

print("Manager assignment removed successfully")


print("\nTEST 8: VALID REASSIGNMENT")

assert service.assign_manager(3, 1)

assert employee3.manager_id == 1
assert len(service.get_direct_reports(1)) == 2

print("Priya reassigned to Arun successfully")


print("\nALL REPORTING INTEGRITY TESTS PASSED")
