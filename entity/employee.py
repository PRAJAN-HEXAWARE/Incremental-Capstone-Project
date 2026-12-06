
class Employee:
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
        self._employee_id = employee_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._department_id = department_id
        self._manager_id = manager_id
        self._hire_date = hire_date
        self._leave_requests = []
        self.salary = salary

        if manager_id == employee_id and manager_id is not None:
            raise ValueError(
                "An employee cannot be their own manager"
            )


    @property
    def employee_id(self):
        return self._employee_id

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        self._first_name = value

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        self._last_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def department_id(self):
        return self._department_id

    @department_id.setter
    def department_id(self, value):
        self._department_id = value

    @property
    def manager_id(self):
        return self._manager_id

    @manager_id.setter
    def manager_id(self, value):
        if value is not None and value == self._employee_id:
            raise ValueError(
                "An employee cannot be their own manager"
            )
        self._manager_id = value

    @property
    def hire_date(self):
        return self._hire_date

    @hire_date.setter
    def hire_date(self, value):
        self._hire_date = value

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError(
                "Salary cannot be negative"
            )
        self._salary = value

    def display_details(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.first_name, self.last_name)
        print("Email:", self.email)
        print("Department ID:", self.department_id)
        print("Manager ID:", self.manager_id)
        print("Hire Date:", self.hire_date)
        print("Salary:", self.salary)


    def request_leave(self, leave_request, existing_requests=None):
        from entity.leave_request import LeaveRequest

        if not isinstance(leave_request, LeaveRequest):
            raise ValueError("Invalid leave request object")

        if leave_request.employee is not self:
            raise ValueError("Leave request belongs to another employee")

        if leave_request.status != "Pending":
            raise ValueError("Only pending leave can be requested")

        leave_request.validate_dates()

        if leave_request.start_date is None or leave_request.end_date is None:
            raise ValueError("Leave dates are required")

        if existing_requests is None:
            existing_requests = []

        all_requests = list(existing_requests) + self._leave_requests

        if any(req.leave_id == leave_request.leave_id
               and req is not leave_request
               for req in all_requests):
            raise ValueError("Leave ID already exists")

        if leave_request in all_requests:
            raise ValueError("Leave request already submitted")

        leave_request.validate_no_overlap(all_requests)

        self._leave_requests.append(leave_request)
        print("Leave request submitted successfully")
        return leave_request

    def get_direct_reports(self, employees=None):
        if employees is None:
            return []

        return [
            employee
            for employee in employees
            if employee.manager_id == self.employee_id
            and employee.employee_id != self.employee_id
        ]


   
