
from dao.i_employee_service import IEmployeeService
from entity.employee import Employee
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    CircularReportingError
)


class EmployeeService(IEmployeeService):

    def __init__(self):
        self._employees = {}

    def _validate_employee(self, employee):
        if not isinstance(employee, Employee):
            raise ValueError("Expected an Employee object")

        if employee.employee_id <= 0:
            raise ValueError("Employee ID must be positive")

        if employee.salary < 0:
            raise ValueError("Salary cannot be negative")

        if employee.manager_id == employee.employee_id:
            raise CircularReportingError(
                "Employee cannot manage themselves"
            )

        if employee.manager_id is not None:
            if employee.manager_id not in self._employees:
                raise EmployeeNotFoundError(
                    "Assigned manager does not exist"
                )

            self._check_reporting_cycle(
                employee.employee_id,
                employee.manager_id
            )

    def _check_reporting_cycle(self, employee_id, manager_id):
        visited = set()
        current_id = manager_id

        while current_id is not None:
            if current_id == employee_id:
                raise CircularReportingError(
                    "Circular reporting hierarchy detected"
                )

            if current_id in visited:
                raise CircularReportingError(
                    "Existing reporting hierarchy contains a cycle"
                )

            visited.add(current_id)

            manager = self._employees.get(current_id)

            if manager is None:
                raise EmployeeNotFoundError(
                    f"Manager {current_id} not found"
                )

            current_id = manager.manager_id

    def get_employee_by_id(self, employee_id):
        employee = self._employees.get(employee_id)

        if employee is None:
            raise EmployeeNotFoundError(
                f"Employee {employee_id} not found"
            )

        return employee

    def get_all_employees(self):
        return list(self._employees.values())

    def add_employee(self, employee_data):
        if not isinstance(employee_data, Employee):
            raise ValueError("Expected an Employee object")

        employee_id = employee_data.employee_id

        if employee_id in self._employees:
            raise ValueError("Employee ID already exists")

        self._validate_employee(employee_data)

        if any(
            employee.email == employee_data.email
            for employee in self._employees.values()
        ):
            raise ValueError("Employee email already exists")

        self._employees[employee_id] = employee_data
        return True

    def update_employee(self, employee_data):
        if not isinstance(employee_data, Employee):
            raise ValueError("Expected an Employee object")

        employee_id = employee_data.employee_id

        if employee_id not in self._employees:
            raise EmployeeNotFoundError(
                f"Employee {employee_id} not found"
            )

        self._validate_employee(employee_data)

        if any(
            existing.employee_id != employee_id
            and existing.email == employee_data.email
            for existing in self._employees.values()
        ):
            raise ValueError("Employee email already exists")

        self._employees[employee_id] = employee_data
        return True

    def delete_employee(self, employee_id):
        employee = self.get_employee_by_id(employee_id)

        if any(
            other.manager_id == employee_id
            for other in self._employees.values()
            if other.employee_id != employee_id
        ):
            raise ValueError(
                "Cannot delete employee with direct reports"
            )

        del self._employees[employee_id]
        return employee

    def assign_manager(self, employee_id, manager_id):
        employee = self.get_employee_by_id(employee_id)

        if manager_id is not None:
            self.get_employee_by_id(manager_id)

            if employee_id == manager_id:
                raise CircularReportingError(
                    "Employee cannot manage themselves"
                )

            self._check_reporting_cycle(
                employee_id,
                manager_id
            )

        employee.manager_id = manager_id
        return True

    def get_direct_reports(self, manager_id):
        self.get_employee_by_id(manager_id)

        return [
            employee
            for employee in self._employees.values()
            if employee.manager_id == manager_id
        ]
