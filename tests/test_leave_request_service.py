
from datetime import date

from dao.leave_request_service import LeaveRequestService
from entity.employee import Employee
from entity.manager import Manager
from entity.leave_request import LeaveRequest
from exception.custom_exceptions import (
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    UnauthorizedApprovalError
)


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

other_manager = Manager(
    employee_id=3,
    first_name="Kiran",
    salary=85000
)

service = LeaveRequestService({
    (2, "Annual"): 5,
    (2, "Sick"): 2
})


print("TEST 1: SUBMIT LEAVE")

leave1 = LeaveRequest(
    101, employee, "Annual",
    date(2026, 12, 15),
    date(2026, 12, 17)
)

assert service.request_leave(leave1)
assert len(service.get_all_leave_requests()) == 1

print("Leave submitted successfully")


print("\nTEST 2: UNAUTHORIZED APPROVAL")

try:
    service.approve_leave(101, other_manager)
except UnauthorizedApprovalError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Unauthorized approval accepted")


print("\nTEST 3: APPROVE LEAVE")

assert service.approve_leave(101, manager)
assert leave1.status == "Approved"

print("Leave Status:", leave1.status)


print("\nTEST 4: LEAVE BALANCE")

balance = service.get_leave_balance(2, "Annual")
assert balance == 2

print("Remaining Annual Leave:", balance)


print("\nTEST 5: OVERLAPPING LEAVE")

leave2 = LeaveRequest(
    102, employee, "Annual",
    date(2026, 12, 16),
    date(2026, 12, 17)
)

try:
    service.request_leave(leave2)
except InvalidLeaveRequestError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Overlapping leave accepted")


print("\nTEST 6: INSUFFICIENT BALANCE")

leave3 = LeaveRequest(
    103, employee, "Annual",
    date(2026, 12, 20),
    date(2026, 12, 24)
)

try:
    service.request_leave(leave3)
except InsufficientLeaveBalanceError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Excess leave accepted")


print("\nTEST 7: SUBMIT AND REJECT LEAVE")

leave4 = LeaveRequest(
    104, employee, "Sick",
    date(2026, 12, 25),
    date(2026, 12, 26)
)

assert service.request_leave(leave4)
assert service.reject_leave(104, manager)
assert leave4.status == "Rejected"

print("Leave Status:", leave4.status)


print("\nTEST 8: DELETE REJECTED LEAVE")

deleted = service.delete_leave_request(104)

assert deleted.leave_id == 104
print("Rejected leave deleted successfully")


print("\nTEST 9: DELETE APPROVED LEAVE")

try:
    service.delete_leave_request(101)
except InvalidLeaveRequestError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Approved leave deleted")


print("\nTEST 10: UPDATE PENDING LEAVE")

leave5 = LeaveRequest(
    105, employee, "Sick",
    date(2027, 1, 5),
    date(2027, 1, 5)
)

assert service.add_leave_request(leave5)

updated = LeaveRequest(
    105, employee, "Sick",
    date(2027, 1, 6),
    date(2027, 1, 7)
)

assert service.update_leave_request(updated)

assert service.get_leave_request_by_id(
    105
).start_date == date(2027, 1, 6)

print("Pending leave updated successfully")


print("\nALL LEAVE REQUEST SERVICE TESTS PASSED")
