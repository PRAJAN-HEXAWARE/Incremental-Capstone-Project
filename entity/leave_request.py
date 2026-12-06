
from datetime import date


class LeaveRequest:

    def __init__(
        self,
        leave_id=0,
        employee=None,
        leave_type="",
        start_date=None,
        end_date=None,
        status="Pending"
    ):
        self._leave_id = leave_id
        self._employee = employee
        self._leave_type = leave_type
        self._start_date = start_date
        self._end_date = end_date
        self._status = "Pending"

        self.validate_dates()

        if status not in ("Pending", "Approved", "Rejected"):
            raise ValueError("Invalid leave status")

        self._status = status

    @property
    def leave_id(self):
        return self._leave_id

    @property
    def employee(self):
        return self._employee

    @property
    def leave_type(self):
        return self._leave_type

    @leave_type.setter
    def leave_type(self, value):
        self._leave_type = value

    @property
    def start_date(self):
        return self._start_date

    @start_date.setter
    def start_date(self, value):
        if self._end_date is not None and value > self._end_date:
            raise ValueError("End date cannot be before start date")
        self._start_date = value

    @property
    def end_date(self):
        return self._end_date

    @end_date.setter
    def end_date(self, value):
        if self._start_date is not None and value < self._start_date:
            raise ValueError("End date cannot be before start date")
        self._end_date = value

    @property
    def status(self):
        return self._status

    def validate_dates(self):
        if self._start_date is None or self._end_date is None:
            return

        if not isinstance(self._start_date, date) or not isinstance(self._end_date, date):
            raise ValueError("Dates must be Python date objects")

        if self._end_date < self._start_date:
            raise ValueError("End date cannot be before start date")

    def calculate_days(self):
        self.validate_dates()

        if self._start_date is None or self._end_date is None:
            return 0

        return (self._end_date - self._start_date).days + 1

    def validate_no_overlap(self, existing_requests):
        for request in existing_requests:
            if (
                request.employee is not None
                and self.employee is not None
                and request.employee.employee_id == self.employee.employee_id
                and request.status == "Approved"
                and request.start_date <= self.end_date
                and request.end_date >= self.start_date
            ):
                raise ValueError(
                    "Leave overlaps with an already-approved leave"
                )

    def approve(self):
        if self._status != "Pending":
            raise ValueError("Only pending requests can be approved")

        self.validate_dates()
        self._status = "Approved"

    def reject(self):
        if self._status != "Pending":
            raise ValueError("Only pending requests can be rejected")

        self._status = "Rejected"

    def display_details(self):
        print("Leave ID:", self.leave_id)
        print("Employee:", self.employee.first_name if self.employee else "None")
        print("Leave Type:", self.leave_type)
        print("Start Date:", self.start_date)
        print("End Date:", self.end_date)
        print("Total Days:", self.calculate_days())
        print("Status:", self.status)
