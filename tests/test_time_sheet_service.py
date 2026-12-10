
from datetime import date

from dao.time_sheet_service import TimesheetService
from entity.employee import Employee
from entity.timesheet import Timesheet
from exception.custom_exceptions import InvalidTimesheetError


service = TimesheetService()

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    salary=45000
)


print("TEST 1: SUBMIT TIMESHEET")

timesheet = Timesheet(
    1, employee, date(2026, 12, 1), 8, 2
)

assert service.submit(timesheet)
print("Timesheet submitted successfully")


print("\nTEST 2: GET TIMESHEET")

found = service.get_timesheet_by_id(1)

assert found.total_hours() == 10
print("Total Hours:", found.total_hours())


print("\nTEST 3: UPDATE TIMESHEET")

updated = Timesheet(
    1, employee, date(2026, 12, 1), 7, 3
)

assert service.update_timesheet(updated)
assert service.get_timesheet_by_id(1).hours_worked == 7

print("Timesheet updated successfully")


print("\nTEST 4: DUPLICATE TIMESHEET ID")

try:
    service.add_timesheet(timesheet)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Duplicate timesheet accepted")


print("\nTEST 5: MISSING EMPLOYEE")

try:
    invalid = Timesheet(
        2, None, date(2026, 12, 2), 8, 0
    )
    service.submit(invalid)
except InvalidTimesheetError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Missing employee accepted")


print("\nTEST 6: MISSING WORK DATE")

try:
    invalid = Timesheet(
        3, employee, None, 8, 0
    )
    service.submit(invalid)
except InvalidTimesheetError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Missing date accepted")


print("\nTEST 7: INVALID HOURS")

try:
    invalid = Timesheet(
        4, employee, date(2026, 12, 3), 25, 0
    )
    service.submit(invalid)
except ValueError as error:
    print("Entity validation successful:", error)
else:
    raise AssertionError("Invalid hours accepted")


print("\nTEST 8: NEGATIVE OVERTIME")

try:
    invalid = Timesheet(
        5, employee, date(2026, 12, 3), 8, -2
    )
    service.submit(invalid)
except ValueError as error:
    print("Entity validation successful:", error)
else:
    raise AssertionError("Negative overtime accepted")


print("\nTEST 9: DELETE TIMESHEET")

deleted = service.delete_timesheet(1)

assert deleted.timesheet_id == 1
assert len(service.get_all_timesheets()) == 0

print("Timesheet deleted successfully")


print("\nALL TIMESHEET SERVICE TESTS PASSED")
