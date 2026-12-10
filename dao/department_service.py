
from dao.i_department_service import IDepartmentService
from entity.department import Department


class DepartmentService(IDepartmentService):

    def __init__(self):
        self._departments = {}

    def get_department_by_id(self, department_id):
        department = self._departments.get(department_id)

        if department is None:
            raise ValueError(
                f"Department {department_id} not found"
            )

        return department

    def get_all_departments(self):
        return list(self._departments.values())

    def add_department(self, department_data):
        if not isinstance(department_data, Department):
            raise ValueError("Expected a Department object")

        if department_data.department_id <= 0:
            raise ValueError("Department ID must be positive")

        if department_data.department_id in self._departments:
            raise ValueError("Department ID already exists")

        if not department_data.department_name.strip():
            raise ValueError("Department name cannot be empty")

        self._departments[department_data.department_id] = (
            department_data
        )

        return True

    def update_department(self, department_data):
        if not isinstance(department_data, Department):
            raise ValueError("Expected a Department object")

        department_id = department_data.department_id

        if department_id not in self._departments:
            raise ValueError(
                f"Department {department_id} not found"
            )

        if not department_data.department_name.strip():
            raise ValueError("Department name cannot be empty")

        self._departments[department_id] = department_data
        return True

    def delete_department(self, department_id):
        department = self.get_department_by_id(department_id)

        if department.headcount() > 0:
            raise ValueError(
                "Cannot delete a department containing employees"
            )

        del self._departments[department_id]
        return department
