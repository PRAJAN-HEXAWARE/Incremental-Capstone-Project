
from datetime import date

from entity.employee import Employee
from entity.manager import Manager
from entity.leave_request import LeaveRequest


manager = Manager(
    employee_id=1,
    first_name="Arun",
    last_name="Kumar",
    salary=80000
)

employee1 = Employee(
    employee_id=2,
    first_name="Rahul",
    last_name="Sharma",
    manager_id=1,
    salary=45000
)

employee2 = Employee(
    employee_id=3,
    first_name="Priya",
    last_name="Ravi",
    manager_id=1,
    salary=50000
)

print("TEST 1: EMPLOYEE DIRECT REPORTS")

employees = [manager, employee1, employee2]

reports = manager.get_direct_reports()

manager.add_direct_report(employee1)
manager.add_direct_report(employee2)

reports = manager.get_direct_reports()

print("Manager:", manager.first_name)
print("Direct Reports:", len(reports))

for employee in reports:
    print(employee.employee_id, employee.first_name)

assert len(reports) == 2

print("\nTEST 2: EMPLOYEE CLASS DIRECT REPORT LOOKUP")

reports = employee1.get_direct_reports(employees)
print("Employee 1 Direct Reports:", len(reports))
assert len(reports) == 0

print("\nTEST 3: SUBMIT LEAVE REQUEST")

leave1 = LeaveRequest(
    leave_id=101,
    employee=employee1,
    leave_type="Annual",
    start_date=date(2026, 12, 15),
    end_date=date(2026, 12, 17)
)

employee1.request_leave(leave1)
print("Leave Status:", leave1.status)

assert leave1.status == "Pending"

print("\nTEST 4: MANAGER APPROVES LEAVE")

manager.approve_leave(leave1)
print("Approved Status:", leave1.status)

assert leave1.status == "Approved"

print("\nTEST 5: OVERLAPPING LEAVE VALIDATION")

try:
    overlapping_leave = LeaveRequest(
        leave_id=102,
        employee=employee1,
        leave_type="Casual",
        start_date=date(2026, 12, 16),
        end_date=date(2026, 12, 18)
    )

    employee1.request_leave(overlapping_leave)

    raise AssertionError("Overlapping leave was accepted")

except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 6: SECOND VALID LEAVE REQUEST")

leave2 = LeaveRequest(
    leave_id=103,
    employee=employee1,
    leave_type="Sick",
    start_date=date(2026, 12, 22),
    end_date=date(2026, 12, 23)
)

employee1.request_leave(leave2)
print("Second Leave Status:", leave2.status)

print("\nTEST 7: DUPLICATE SUBMISSION")

try:
    employee1.request_leave(leave2)
    raise AssertionError("Duplicate leave was accepted")
except ValueError as error:
    print("Validation successful:", error)

print("\nALL EMPLOYEE BUSINESS METHOD TESTS COMPLETED")
