
from dao.i_department_service import IDepartmentService
from entity.department import Department


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    IDepartmentService()
    raise AssertionError("Abstract class was instantiated")
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: CONCRETE IMPLEMENTATION")


class MockDepartmentService(IDepartmentService):

    def __init__(self):
        self.departments = {}

    def get_department_by_id(self, department_id):
        return self.departments.get(department_id)

    def get_all_departments(self):
        return list(self.departments.values())

    def add_department(self, department_data):
        self.departments[department_data.department_id] = department_data
        return True

    def update_department(self, department_data):
        self.departments[department_data.department_id] = department_data
        return True

    def delete_department(self, department_id):
        return self.departments.pop(department_id, None)


service = MockDepartmentService()

print(
    "Implements IDepartmentService:",
    isinstance(service, IDepartmentService)
)

assert isinstance(service, IDepartmentService)


print("\nTEST 3: ADD DEPARTMENT")

department = Department(
    department_id=10,
    department_name="Information Technology",
    plant_id=1
)

service.add_department(department)

assert service.get_department_by_id(10) is department
print("Department added successfully")


print("\nTEST 4: GET ALL DEPARTMENTS")

departments = service.get_all_departments()

assert len(departments) == 1
print("Total Departments:", len(departments))


print("\nTEST 5: UPDATE DEPARTMENT")

department.department_name = "IT Operations"

service.update_department(department)

assert service.get_department_by_id(10).department_name == "IT Operations"
print("Department updated successfully")


print("\nTEST 6: DELETE DEPARTMENT")

service.delete_department(10)

assert service.get_department_by_id(10) is None
print("Department deleted successfully")


print("\nALL DEPARTMENT INTERFACE TESTS PASSED")
