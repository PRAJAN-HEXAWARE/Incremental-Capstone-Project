
from datetime import date


class Timesheet:

    def __init__(
        self,
        timesheet_id=0,
        employee=None,
        work_date=None,
        hours_worked=0,
        overtime_hours=0
    ):
        self._timesheet_id = timesheet_id
        self._employee = employee
        self._work_date = None
        self._hours_worked = 0
        self._overtime_hours = 0

        self.work_date = work_date
        self.hours_worked = hours_worked
        self.overtime_hours = overtime_hours

    @property
    def timesheet_id(self):
        return self._timesheet_id

    @property
    def employee(self):
        return self._employee

    @property
    def work_date(self):
        return self._work_date

    @work_date.setter
    def work_date(self, value):
        if value is not None and not isinstance(value, date):
            raise ValueError("Work date must be a date object")
        self._work_date = value

    @property
    def hours_worked(self):
        return self._hours_worked

    @hours_worked.setter
    def hours_worked(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Hours worked must be numeric")

        if value < 0 or value > 24:
            raise ValueError(
                "Hours worked must be between 0 and 24"
            )

        if value + self._overtime_hours > 24:
            raise ValueError(
                "Total daily hours cannot exceed 24"
            )

        self._hours_worked = value

    @property
    def overtime_hours(self):
        return self._overtime_hours

    @overtime_hours.setter
    def overtime_hours(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Overtime hours must be numeric")

        if value < 0:
            raise ValueError(
                "Overtime hours cannot be negative"
            )

        if self._hours_worked + value > 24:
            raise ValueError(
                "Total daily hours cannot exceed 24"
            )

        self._overtime_hours = value

    def validate_hours(self):
        if self.hours_worked < 0 or self.hours_worked > 24:
            raise ValueError("Invalid working hours")

        if self.overtime_hours < 0:
            raise ValueError("Invalid overtime hours")

        if self.hours_worked + self.overtime_hours > 24:
            raise ValueError("Total daily hours cannot exceed 24")

        return True

    def total_hours(self):
        return self.hours_worked + self.overtime_hours

    def display_details(self):
        print("Timesheet ID:", self.timesheet_id)
        print(
            "Employee:",
            self.employee.first_name if self.employee else "None"
        )
        print("Work Date:", self.work_date)
        print("Hours Worked:", self.hours_worked)
        print("Overtime Hours:", self.overtime_hours)
        print("Total Hours:", self.total_hours())
