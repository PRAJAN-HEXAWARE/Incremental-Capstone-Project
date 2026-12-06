
from datetime import date
from entity.employee import Employee
from entity.timesheet import Timesheet


employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    salary=45000
)

print("TEST 1: CREATE TIMESHEET")

timesheet = Timesheet(
    timesheet_id=1,
    employee=employee,
    work_date=date(2026, 12, 5),
    hours_worked=8,
    overtime_hours=2
)

timesheet.display_details()

print("\nTEST 2: VALIDATE WORKING HOURS")
print("Hours Validation:", timesheet.validate_hours())

print("\nTEST 3: NEGATIVE WORKING HOURS")

try:
    timesheet.hours_worked = -5
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 4: HOURS GREATER THAN 24")

try:
    timesheet.hours_worked = 25
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 5: NEGATIVE OVERTIME")

try:
    timesheet.overtime_hours = -2
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 6: TOTAL HOURS EXCEEDING 24")

try:
    timesheet.overtime_hours = 20
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 7: UPDATE VALID HOURS")

timesheet.hours_worked = 7
timesheet.overtime_hours = 3

print("Updated Total Hours:", timesheet.total_hours())

print("\nTEST 8: DEFAULT TIMESHEET")

default_timesheet = Timesheet()
print("Default Hours:", default_timesheet.hours_worked)
print("Default Overtime:", default_timesheet.overtime_hours)
