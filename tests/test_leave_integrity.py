
from datetime import date

from dao.leave_request_service import LeaveRequestService
from entity.employee import Employee
from entity.manager import Manager
from entity.leave_request import LeaveRequest
from exception.custom_exceptions import InvalidLeaveRequestError


manager = Manager(
    employee_id=1,
    first_name="Arun",
    salary=80000
)

employee = Employee(
    employee_id=2,
    first_name="Rahul",
    manager_id=1,
    salary=45000
)

service = LeaveRequestService({
    (2, "Annual"): 10
})

print("TEST 1: APPROVE VALID LEAVE")

leave = LeaveRequest(
    101, employee, "Annual",
    date(2026, 12, 15),
    date(2026, 12, 17)
)

service.request_leave(leave)
service.approve_leave(101, manager)

assert leave.status == "Approved"
print("Leave approved successfully")


print("\nTEST 2: BLOCK APPROVED LEAVE UPDATE")

replacement = LeaveRequest(
    101, employee, "Annual",
    date(2026, 12, 20),
    date(2026, 12, 21)
)

try:
    service.update_leave_request(replacement)
except InvalidLeaveRequestError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Approved leave was modified")


print("\nTEST 3: ORIGINAL APPROVAL PRESERVED")

stored = service.get_leave_request_by_id(101)

assert stored.status == "Approved"
assert stored.start_date == date(2026, 12, 15)
assert stored.end_date == date(2026, 12, 17)

print("Original approved leave preserved")


print("\nTEST 4: BALANCE PRESERVED")

assert service.get_leave_balance(2, "Annual") == 7
print("Remaining Leave Balance: 7")


print("\nALL LEAVE INTEGRITY TESTS PASSED")
