
from datetime import date
from entity.employee import Employee
from entity.leave_request import LeaveRequest


employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    salary=45000
)

print("TEST 1: CREATE LEAVE REQUEST")

leave1 = LeaveRequest(
    leave_id=1,
    employee=employee,
    leave_type="Annual",
    start_date=date(2026, 12, 10),
    end_date=date(2026, 12, 12)
)

leave1.display_details()

print("\nTEST 2: APPROVE LEAVE")

leave1.approve()
print("Updated Status:", leave1.status)

print("\nTEST 3: REJECT LEAVE")

leave2 = LeaveRequest(
    leave_id=2,
    employee=employee,
    leave_type="Sick",
    start_date=date(2026, 12, 20),
    end_date=date(2026, 12, 21)
)

leave2.reject()
print("Updated Status:", leave2.status)

print("\nTEST 4: INVALID DATE VALIDATION")

try:
    invalid_leave = LeaveRequest(
        leave_id=3,
        employee=employee,
        leave_type="Casual",
        start_date=date(2026, 12, 25),
        end_date=date(2026, 12, 22)
    )
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 5: OVERLAPPING LEAVE")

try:
    leave3 = LeaveRequest(
        leave_id=4,
        employee=employee,
        leave_type="Annual",
        start_date=date(2026, 12, 11),
        end_date=date(2026, 12, 14)
    )

    leave3.validate_no_overlap([leave1])

except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 6: LEAVE DURATION")

print("Leave 1 Duration:", leave1.calculate_days(), "days")
print("Leave 2 Duration:", leave2.calculate_days(), "days")
