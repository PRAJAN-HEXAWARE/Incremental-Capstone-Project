
from dao.department_service import DepartmentService
from entity.department import Department
from entity.employee import Employee


service = DepartmentService()

print("TEST 1: ADD DEPARTMENTS")

department1 = Department(
    department_id=10,
    department_name="Information Technology",
    plant_id=1
)

department2 = Department(
    department_id=20,
    department_name="Human Resources",
    plant_id=1
)

assert service.add_department(department1)
assert service.add_department(department2)

print("Departments Added:", len(service.get_all_departments()))


print("\nTEST 2: GET DEPARTMENT BY ID")

found = service.get_department_by_id(10)

assert found.department_name == "Information Technology"
print("Department Found:", found.department_name)


print("\nTEST 3: UPDATE DEPARTMENT")

updated_department = Department(
    department_id=10,
    department_name="IT Operations",
    plant_id=1
)

assert service.update_department(updated_department)

print(
    "Updated Name:",
    service.get_department_by_id(10).department_name
)


print("\nTEST 4: DUPLICATE DEPARTMENT")

try:
    service.add_department(department2)
    raise AssertionError("Duplicate department accepted")
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 5: DEPARTMENT NOT FOUND")

try:
    service.get_department_by_id(999)
    raise AssertionError("Missing department accepted")
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 6: INVALID DEPARTMENT NAME")

try:
    invalid_department = Department(
        department_id=30,
        department_name="",
        plant_id=1
    )

    service.add_department(invalid_department)
    raise AssertionError("Empty department name accepted")

except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 7: DELETE DEPARTMENT WITH EMPLOYEES")

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    salary=45000
)

updated_department.add_employee(employee)

try:
    service.delete_department(10)
    raise AssertionError("Department with employees deleted")
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 8: DELETE EMPTY DEPARTMENT")

deleted = service.delete_department(20)

assert deleted.department_id == 20
assert len(service.get_all_departments()) == 1

print("Deleted Department:", deleted.department_name)


print("\nTEST 9: INVALID OBJECT")

try:
    service.add_department("Invalid Department")
    raise AssertionError("Invalid object accepted")
except ValueError as error:
    print("Validation successful:", error)


print("\nALL DEPARTMENT SERVICE TESTS PASSED")
