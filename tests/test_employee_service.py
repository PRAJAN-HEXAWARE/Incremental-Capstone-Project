
from dao.employee_service import EmployeeService
from entity.employee import Employee
from entity.manager import Manager
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    CircularReportingError
)


service = EmployeeService()

print("TEST 1: ADD EMPLOYEES")

manager = Manager(
    employee_id=1,
    first_name="Arun",
    last_name="Kumar",
    email="arun@workhub.com",
    salary=85000
)

employee1 = Employee(
    employee_id=2,
    first_name="Rahul",
    last_name="Sharma",
    email="rahul@workhub.com",
    manager_id=1,
    salary=45000
)

employee2 = Employee(
    employee_id=3,
    first_name="Priya",
    last_name="Ravi",
    email="priya@workhub.com",
    manager_id=1,
    salary=50000
)

assert service.add_employee(manager)
assert service.add_employee(employee1)
assert service.add_employee(employee2)

print("Employees added:", len(service.get_all_employees()))


print("\nTEST 2: GET EMPLOYEE BY ID")

found = service.get_employee_by_id(2)
print("Employee Found:", found.first_name)

assert found.employee_id == 2


print("\nTEST 3: UPDATE EMPLOYEE")

updated_employee = Employee(
    employee_id=2,
    first_name="Rahul",
    last_name="Sharma",
    email="rahul@workhub.com",
    manager_id=1,
    salary=55000
)

assert service.update_employee(updated_employee)
print(
    "Updated Salary:",
    service.get_employee_by_id(2).salary
)


print("\nTEST 4: DUPLICATE EMPLOYEE")

try:
    service.add_employee(employee1)
    raise AssertionError("Duplicate employee accepted")
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 5: EMPLOYEE NOT FOUND")

try:
    service.get_employee_by_id(999)
    raise AssertionError("Missing employee accepted")
except EmployeeNotFoundError as error:
    print("Validation successful:", error)


print("\nTEST 6: DIRECT REPORTS")

reports = service.get_direct_reports(1)

print("Manager Direct Reports:", len(reports))

assert len(reports) == 2


print("\nTEST 7: SELF-MANAGEMENT")

try:
    service.assign_manager(2, 2)
    raise AssertionError("Self-management accepted")
except CircularReportingError as error:
    print("Validation successful:", error)


print("\nTEST 8: CIRCULAR REPORTING")

try:
    service.assign_manager(1, 2)
    raise AssertionError("Circular reporting accepted")
except CircularReportingError as error:
    print("Validation successful:", error)


print("\nTEST 9: DELETE EMPLOYEE WITH REPORTS")

try:
    service.delete_employee(1)
    raise AssertionError("Manager deletion accepted")
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 10: DELETE EMPLOYEE")

deleted = service.delete_employee(3)

print("Deleted Employee:", deleted.first_name)
print("Remaining Employees:", len(service.get_all_employees()))

assert len(service.get_all_employees()) == 2


print("\nTEST 11: ASSIGN MANAGER")

assert service.assign_manager(2, None)
assert service.get_employee_by_id(2).manager_id is None

print("Manager assignment updated successfully")


print("\nTEST 12: INVALID MANAGER")

try:
    service.assign_manager(2, 999)
    raise AssertionError("Invalid manager accepted")
except EmployeeNotFoundError as error:
    print("Validation successful:", error)


print("\nALL EMPLOYEE SERVICE TESTS PASSED")
