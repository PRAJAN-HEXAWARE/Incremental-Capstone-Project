
from dao.i_leave_request_service import ILeaveRequestService
from entity.leave_request import LeaveRequest
from exception.custom_exceptions import (
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    UnauthorizedApprovalError
)


class LeaveRequestService(ILeaveRequestService):

    def __init__(self, leave_balances=None):
        self._requests = {}
        self._leave_balances = dict(leave_balances or {})

    def _validate(self, request):
        if not isinstance(request, LeaveRequest):
            raise ValueError("Expected a LeaveRequest object")

        if request.leave_id <= 0:
            raise ValueError("Leave ID must be positive")

        if request.employee is None:
            raise InvalidLeaveRequestError(
                "Employee is required"
            )

        try:
            request.validate_dates()
        except (ValueError, TypeError) as error:
            raise InvalidLeaveRequestError(
                str(error)
            ) from error

        if request.start_date is None or request.end_date is None:
            raise InvalidLeaveRequestError(
                "Leave dates are required"
            )

    def _check_overlap(self, request):
        for existing in self._requests.values():
            if existing.leave_id == request.leave_id:
                continue

            if (
                existing.employee.employee_id
                == request.employee.employee_id
                and existing.status == "Approved"
                and existing.start_date <= request.end_date
                and existing.end_date >= request.start_date
            ):
                raise InvalidLeaveRequestError(
                    "Leave overlaps an approved request"
                )

    def _check_balance(self, request):
        key = (
            request.employee.employee_id,
            request.leave_type
        )

        remaining = self._leave_balances.get(key, 0)
        requested = request.calculate_days()

        if requested > remaining:
            raise InsufficientLeaveBalanceError(
                f"Insufficient leave balance. "
                f"Remaining: {remaining} days"
            )

    def get_leave_request_by_id(self, leave_request_id):
        request = self._requests.get(leave_request_id)

        if request is None:
            raise ValueError("Leave request not found")

        return request

    def get_all_leave_requests(self):
        return list(self._requests.values())

    def add_leave_request(self, leave_request_data):
        request = leave_request_data
        self._validate(request)

        if request.leave_id in self._requests:
            raise ValueError("Leave ID already exists")

        if request.status != "Pending":
            raise InvalidLeaveRequestError(
                "New leave request must be Pending"
            )

        self._check_overlap(request)
        self._check_balance(request)

        self._requests[request.leave_id] = request
        return True

    
    def update_leave_request(self, leave_request_data):
        request = leave_request_data
        self._validate(request)

        existing = self.get_leave_request_by_id(
            request.leave_id
        )

        if existing.status != "Pending":
            raise InvalidLeaveRequestError(
                "Only pending leave requests can be modified"
            )

        if request.status != "Pending":
            raise InvalidLeaveRequestError(
                "Updated leave request must remain Pending"
            )

        if (
            existing.employee.employee_id
            != request.employee.employee_id
        ):
            raise InvalidLeaveRequestError(
                "Leave request employee cannot be changed"
            )

        self._check_overlap(request)
        self._check_balance(request)

        self._requests[request.leave_id] = request
        return True


    def delete_leave_request(self, leave_request_id):
        request = self.get_leave_request_by_id(leave_request_id)

        if request.status == "Approved":
            raise InvalidLeaveRequestError(
                "Approved leave cannot be deleted"
            )

        del self._requests[leave_request_id]
        return request

    def request_leave(self, request):
        return self.add_leave_request(request)

    def approve_leave(self, leave_request_id, manager):
        request = self.get_leave_request_by_id(
            leave_request_id
        )

        if (
            manager is None
            or manager.employee_id
            != request.employee.manager_id
        ):
            raise UnauthorizedApprovalError(
                "Only the reporting manager can approve leave"
            )

        if request.status != "Pending":
            raise InvalidLeaveRequestError(
                "Only pending leave can be approved"
            )

        self._validate(request)
        self._check_overlap(request)
        self._check_balance(request)

        key = (
            request.employee.employee_id,
            request.leave_type
        )

        requested_days = request.calculate_days()

        request.approve()

        self._leave_balances[key] -= requested_days
        return True

    def reject_leave(self, leave_request_id, manager):
        request = self.get_leave_request_by_id(
            leave_request_id
        )

        if (
            manager is None
            or manager.employee_id
            != request.employee.manager_id
        ):
            raise UnauthorizedApprovalError(
                "Only the reporting manager can reject leave"
            )

        if request.status != "Pending":
            raise InvalidLeaveRequestError(
                "Only pending leave can be rejected"
            )

        request.reject()
        return True

    def get_leave_balance(self, employee_id, leave_type):
        return self._leave_balances.get(
            (employee_id, leave_type), 0
        )
