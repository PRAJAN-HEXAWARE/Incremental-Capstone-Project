
from datetime import date
from decimal import Decimal
from subprocess import run
import sys

from main.workhub_console import (
    TABLES,
    convert_value,
    validate_record
)
from dao.sql_crud_services import SQLTableService
from util.db_connection import DBConnection


print("TEST 1: ALL SIX MODULES CONFIGURED")

assert len(TABLES) == 6
print("Six modules available")


print("\nTEST 2: INPUT CONVERSION")

assert convert_value("42", "int") == 42
assert convert_value("45000.50", "decimal") == Decimal("45000.50")
assert convert_value("2026-12-10", "date") == date(2026, 12, 10)

print("Input conversion passed")


print("\nTEST 3: DATABASE READ")

connection = DBConnection.get_connection()

try:
    service = SQLTableService(
        "Plant",
        "PlantID",
        ["PlantName", "City"],
        connection
    )

    records = service.get_all()

    assert len(records) >= 50
    print("Database records retrieved successfully")


    print("\nTEST 4: NEGATIVE SALARY VALIDATION")

    employee_service = SQLTableService(
        "Employee",
        "EmployeeID",
        list(TABLES["3"][2]),
        connection
    )

    try:
        validate_record(
            "Employee",
            {"Salary": Decimal("-100")},
            employee_service
        )
    except ValueError:
        print("Negative salary rejected")
    else:
        raise AssertionError("Negative salary accepted")


    print("\nTEST 5: EXCESSIVE WORKING HOURS")

    timesheet_service = SQLTableService(
        "Timesheet",
        "TimesheetID",
        list(TABLES["5"][2]),
        connection
    )

    try:
        validate_record(
            "Timesheet",
            {
                "HoursWorked": Decimal("20"),
                "OvertimeHours": Decimal("6")
            },
            timesheet_service
        )
    except ValueError:
        print("Invalid working hours rejected")
    else:
        raise AssertionError("Invalid working hours accepted")

finally:
    connection.close()


print("\nTEST 6: CONSOLE STARTUP AND EXIT")

result = run(
    [sys.executable, "-m", "main.workhub_console"],
    input="0\n",
    text=True,
    capture_output=True,
    timeout=20
)

assert result.returncode == 0, result.stderr
assert "WELCOME TO WORKHUB" in result.stdout
assert "Thank you for using WorkHub" in result.stdout

print("Console starts and exits successfully")


print("\nALL WORKHUB CONSOLE TESTS PASSED")
