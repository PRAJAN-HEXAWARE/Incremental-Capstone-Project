
from entity.employee import Employee


class Department:

    def __init__(
        self,
        department_id=0,
        department_name="",
        plant_id=None
    ):
        self._department_id = department_id
        self._department_name = department_name
        self._plant_id = plant_id
        self._employees = []

    @property
    def department_id(self):
        return self._department_id

    @property
    def department_name(self):
        return self._department_name

    @department_name.setter
    def department_name(self, value):
        self._department_name = value

    @property
    def plant_id(self):
        return self._plant_id

    @plant_id.setter
    def plant_id(self, value):
        self._plant_id = value

    @property
    def employees(self):
        return self._employees.copy()

    def add_employee(self, employee):
        if not isinstance(employee, Employee):
            raise ValueError("Only Employee objects are allowed")

        if employee in self._employees:
            raise ValueError("Employee already exists in department")

        employee.department_id = self._department_id
        self._employees.append(employee)

    def headcount(self):
        return len(self._employees)

    def display_details(self):
        print("Department ID:", self.department_id)
        print("Department Name:", self.department_name)
        print("Plant ID:", self.plant_id)
        print("Total Employees:", self.headcount())
