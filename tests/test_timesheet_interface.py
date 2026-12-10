
from datetime import date

from dao.i_timesheet_service import ITimesheetService
from entity.employee import Employee
from entity.timesheet import Timesheet


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    ITimesheetService()
    raise AssertionError("Abstract class was instantiated")
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: CONCRETE IMPLEMENTATION")


class MockTimesheetService(ITimesheetService):

    def __init__(self):
        self.timesheets = {}

    def get_timesheet_by_id(self, timesheet_id):
        return self.timesheets.get(timesheet_id)

    def get_all_timesheets(self):
        return list(self.timesheets.values())

    def add_timesheet(self, timesheet_data):
        self.timesheets[timesheet_data.timesheet_id] = timesheet_data
        return True

    def update_timesheet(self, timesheet_data):
        self.timesheets[timesheet_data.timesheet_id] = timesheet_data
        return True

    def delete_timesheet(self, timesheet_id):
        return self.timesheets.pop(timesheet_id, None)


service = MockTimesheetService()

assert isinstance(service, ITimesheetService)
print("Implements ITimesheetService: True")


print("\nTEST 3: ADD TIMESHEET")

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    salary=45000
)

timesheet = Timesheet(
    timesheet_id=1,
    employee=employee,
    work_date=date(2026, 12, 5),
    hours_worked=8,
    overtime_hours=2
)

assert service.add_timesheet(timesheet) is True
assert service.get_timesheet_by_id(1) is timesheet

print("Timesheet added successfully")


print("\nTEST 4: GET ALL TIMESHEETS")

timesheets = service.get_all_timesheets()

assert len(timesheets) == 1
print("Total Timesheets:", len(timesheets))


print("\nTEST 5: UPDATE TIMESHEET")

timesheet.hours_worked = 7
timesheet.overtime_hours = 3

assert service.update_timesheet(timesheet) is True
assert service.get_timesheet_by_id(1).total_hours() == 10

print("Timesheet updated successfully")
print("Updated Total Hours:", timesheet.total_hours())


print("\nTEST 6: DELETE TIMESHEET")

deleted = service.delete_timesheet(1)

assert deleted is timesheet
assert service.get_timesheet_by_id(1) is None

print("Timesheet deleted successfully")


print("\nALL TIMESHEET INTERFACE TESTS PASSED")
