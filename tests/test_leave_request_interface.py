
from datetime import date

from dao.i_leave_request_service import ILeaveRequestService
from entity.employee import Employee
from entity.leave_request import LeaveRequest


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    ILeaveRequestService()
    raise AssertionError("Abstract class was instantiated")
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: CONCRETE IMPLEMENTATION")


class MockLeaveRequestService(ILeaveRequestService):

    def __init__(self):
        self.requests = {}

    def get_leave_request_by_id(self, leave_request_id):
        return self.requests.get(leave_request_id)

    def get_all_leave_requests(self):
        return list(self.requests.values())

    def add_leave_request(self, leave_request_data):
        self.requests[leave_request_data.leave_id] = leave_request_data
        return True

    def update_leave_request(self, leave_request_data):
        self.requests[leave_request_data.leave_id] = leave_request_data
        return True

    def delete_leave_request(self, leave_request_id):
        return self.requests.pop(leave_request_id, None)


service = MockLeaveRequestService()

assert isinstance(service, ILeaveRequestService)
print("Implements ILeaveRequestService: True")


print("\nTEST 3: ADD LEAVE REQUEST")

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    salary=45000
)

leave = LeaveRequest(
    leave_id=1,
    employee=employee,
    leave_type="Annual",
    start_date=date(2026, 12, 15),
    end_date=date(2026, 12, 17)
)

assert service.add_leave_request(leave) is True
assert service.get_leave_request_by_id(1) is leave

print("Leave request added successfully")


print("\nTEST 4: GET ALL LEAVE REQUESTS")

requests = service.get_all_leave_requests()

assert len(requests) == 1
print("Total Leave Requests:", len(requests))


print("\nTEST 5: UPDATE LEAVE REQUEST")

leave.approve()
assert service.update_leave_request(leave) is True

assert service.get_leave_request_by_id(1).status == "Approved"
print("Leave request updated successfully")
print("Updated Status:", leave.status)


print("\nTEST 6: DELETE LEAVE REQUEST")

deleted = service.delete_leave_request(1)

assert deleted is leave
assert service.get_leave_request_by_id(1) is None

print("Leave request deleted successfully")


print("\nALL LEAVE REQUEST INTERFACE TESTS PASSED")
