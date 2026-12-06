
from entity.employee import Employee


class Manager(Employee):

    def __init__(
        self,
        employee_id=0,
        first_name="",
        last_name="",
        email="",
        department_id=None,
        manager_id=None,
        hire_date=None,
        salary=0
    ):
        super().__init__(
            employee_id,
            first_name,
            last_name,
            email,
            department_id,
            manager_id,
            hire_date,
            salary
        )

        self._direct_reports = []

    @property
    def direct_reports(self):
        return self._direct_reports.copy()

    def add_direct_report(self, employee):
        if not isinstance(employee, Employee):
            raise ValueError("Only Employee objects are allowed")

        if employee.employee_id == self.employee_id:
            raise ValueError("A manager cannot manage themselves")

        if employee in self._direct_reports:
            raise ValueError("Employee already assigned")

        employee.manager_id = self.employee_id
        self._direct_reports.append(employee)

    def get_direct_reports(self):
        return self.direct_reports

    def approve_leave(self, leave_request):
        if leave_request.employee.manager_id != self.employee_id:
            raise ValueError("Unauthorized leave approval")

        leave_request.approve()

    def conduct_review(self, employee):
        if employee not in self._direct_reports:
            raise ValueError("Employee is not a direct report")

        print(
            f"Conducting performance review for "
            f"{employee.first_name} {employee.last_name}"
        )

    def display_details(self):
        super().display_details()
        print("Role: Manager")
        print("Direct Reports:", len(self._direct_reports))