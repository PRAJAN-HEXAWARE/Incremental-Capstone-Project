
from dao.i_timesheet_service import ITimesheetService
from entity.timesheet import Timesheet
from exception.custom_exceptions import InvalidTimesheetError


class TimesheetService(ITimesheetService):

    def __init__(self):
        self._timesheets = {}

    def _validate(self, timesheet):
        if not isinstance(timesheet, Timesheet):
            raise ValueError("Expected a Timesheet object")

        if timesheet.timesheet_id <= 0:
            raise ValueError("Timesheet ID must be positive")

        if timesheet.employee is None:
            raise InvalidTimesheetError(
                "Employee is required"
            )

        if timesheet.work_date is None:
            raise InvalidTimesheetError(
                "Work date is required"
            )

        try:
            timesheet.validate_hours()
        except (ValueError, TypeError) as error:
            raise InvalidTimesheetError(
                str(error)
            ) from error

        if (
            timesheet.hours_worked < 0
            or timesheet.hours_worked > 24
            or timesheet.overtime_hours < 0
            or timesheet.total_hours() > 24
        ):
            raise InvalidTimesheetError(
                "Invalid daily working hours"
            )

    def get_timesheet_by_id(self, timesheet_id):
        timesheet = self._timesheets.get(timesheet_id)

        if timesheet is None:
            raise ValueError("Timesheet not found")

        return timesheet

    def get_all_timesheets(self):
        return list(self._timesheets.values())

    def add_timesheet(self, timesheet_data):
        self._validate(timesheet_data)

        if timesheet_data.timesheet_id in self._timesheets:
            raise ValueError("Timesheet ID already exists")

        self._timesheets[timesheet_data.timesheet_id] = (
            timesheet_data
        )
        return True

    def update_timesheet(self, timesheet_data):
        self._validate(timesheet_data)

        timesheet_id = timesheet_data.timesheet_id

        if timesheet_id not in self._timesheets:
            raise ValueError("Timesheet not found")

        self._timesheets[timesheet_id] = timesheet_data
        return True

    def delete_timesheet(self, timesheet_id):
        timesheet = self.get_timesheet_by_id(timesheet_id)
        del self._timesheets[timesheet_id]
        return timesheet

    def submit(self, timesheet):
        return self.add_timesheet(timesheet)
