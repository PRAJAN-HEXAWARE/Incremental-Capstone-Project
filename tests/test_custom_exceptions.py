
from exception.custom_exceptions import (
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    InvalidTimesheetError,
    UnauthorizedApprovalError,
    DuplicateReviewError,
    EmployeeNotFoundError,
    CircularReportingError
)


exceptions = [
    (
        InvalidLeaveRequestError,
        "Invalid leave date or overlapping leave"
    ),
    (
        InsufficientLeaveBalanceError,
        "Insufficient leave balance"
    ),
    (
        InvalidTimesheetError,
        "Invalid timesheet hours"
    ),
    (
        UnauthorizedApprovalError,
        "Unauthorized leave approval"
    ),
    (
        DuplicateReviewError,
        "Duplicate performance review"
    ),
    (
        EmployeeNotFoundError,
        "Employee not found"
    ),
    (
        CircularReportingError,
        "Circular reporting hierarchy detected"
    )
]


print("TEST 1: VERIFY EXCEPTION INHERITANCE")

for error_class, message in exceptions:
    assert issubclass(error_class, Exception)
    print(error_class.__name__, "- Valid")


print("\nTEST 2: RAISE AND HANDLE EACH EXCEPTION")

for error_class, message in exceptions:
    try:
        raise error_class(message)
    except error_class as error:
        assert str(error) == message
        print(error_class.__name__, "- Caught successfully")


print("\nTEST 3: VALID INPUT DOES NOT RAISE EXCEPTIONS")

def validate_salary(salary):
    if salary < 0:
        raise ValueError("Salary cannot be negative")
    return True


assert validate_salary(45000) is True
print("Valid input accepted")


print("\nTEST 4: EXCEPTION CHAINING")

try:
    try:
        raise ValueError("Original validation error")
    except ValueError as original_error:
        raise InvalidLeaveRequestError(
            "Leave request processing failed"
        ) from original_error
except InvalidLeaveRequestError as error:
    assert isinstance(error.__cause__, ValueError)
    print("Exception chaining successful")


print("\nALL CUSTOM EXCEPTION TESTS PASSED")
