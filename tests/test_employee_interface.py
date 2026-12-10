
from dao.i_employee_service import IEmployeeService


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    service = IEmployeeService()
    raise AssertionError(
        "Abstract class was instantiated"
    )
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: IMPLEMENT CONCRETE CLASS")


class MockEmployeeService(IEmployeeService):

    def __init__(self):
        self.employees = {}

    def get_employee_by_id(self, employee_id):
        return self.employees.get(employee_id)

    def get_all_employees(self):
        return list(self.employees.values())

    def add_employee(self, employee_data):
        self.employees[employee_data.employee_id] = employee_data
        return True

    def update_employee(self, employee_data):
        self.employees[employee_data.employee_id] = employee_data
        return True

    def delete_employee(self, employee_id):
        return self.employees.pop(employee_id, None)


service = MockEmployeeService()

print("Concrete service created successfully")


print("\nTEST 3: VERIFY INTERFACE INHERITANCE")

print(
    "Implements IEmployeeService:",
    isinstance(service, IEmployeeService)
)

assert isinstance(service, IEmployeeService)


print("\nTEST 4: VERIFY ABSTRACT METHODS")

required_methods = [
    "get_employee_by_id",
    "get_all_employees",
    "add_employee",
    "update_employee",
    "delete_employee"
]

for method_name in required_methods:
    assert callable(getattr(service, method_name))
    print(method_name, "- Implemented")


print("\nALL EMPLOYEE INTERFACE TESTS PASSED")
