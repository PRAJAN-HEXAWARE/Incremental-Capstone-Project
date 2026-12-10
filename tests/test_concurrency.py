
from datetime import date
from decimal import Decimal

from dao.concurrency_service import ConcurrencyService
from entity.employee import Employee
from entity.leave_request import LeaveRequest
from entity.performance_review import PerformanceReview


def section(title):
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)


manager = Employee(
    employee_id=1,
    first_name="Arun",
    last_name="Kumar",
    salary=80000
)

employees = [manager]

for i in range(2, 13):
    employee = Employee(
        employee_id=i,
        first_name=f"Employee{i}",
        last_name="WorkHub",
        manager_id=1,
        salary=40000 + i * 1000
    )
    employees.append(employee)


section("TEST 1: SEQUENTIAL MONTHLY PAYROLL")

deductions = {
    employee.employee_id: 2000
    for employee in employees
}

sequential = ConcurrencyService.calculate_monthly_payroll(
    employees,
    deductions=deductions,
    concurrent=False
)

print("Started:", sequential["started_at"])
print("Finished:", sequential["finished_at"])
print(
    "Execution Time:",
    round(sequential["elapsed_seconds"], 4),
    "seconds"
)
print("Payroll Records:", len(sequential["records"]))
print("Total Net Pay:", sequential["total_net_pay"])

assert len(sequential["records"]) == 12


section("TEST 2: CONCURRENT MONTHLY PAYROLL")

parallel = ConcurrencyService.calculate_monthly_payroll(
    employees,
    deductions=deductions,
    workers=4,
    concurrent=True
)

print("Started:", parallel["started_at"])
print("Finished:", parallel["finished_at"])
print(
    "Execution Time:",
    round(parallel["elapsed_seconds"], 4),
    "seconds"
)
print("Payroll Records:", len(parallel["records"]))
print("Total Net Pay:", parallel["total_net_pay"])

assert len(parallel["records"]) == 12
assert (
    parallel["total_net_pay"]
    == sequential["total_net_pay"]
)

print(
    "Speedup:",
    round(
        sequential["elapsed_seconds"]
        / parallel["elapsed_seconds"],
        2
    ),
    "x"
)

print("Payroll calculations verified")


section("TEST 3: BULK LEAVE BALANCE RECALCULATION")

balances = [
    (2, "Annual", 12, 5, 4),
    (3, "Annual", 10, 5, 6),
    (4, "Sick", 6, 2, 3),
    (5, "Casual", 8, 2, 5)
]

updated_balances = (
    ConcurrencyService.recalculate_leave_balances(
        balances
    )
)

for key, balance in sorted(updated_balances.items()):
    print(
        "Employee:",
        key[0],
        "Leave Type:",
        key[1],
        "Remaining:",
        balance
    )

assert updated_balances == {
    (2, "Annual"): 13,
    (3, "Annual"): 9,
    (4, "Sick"): 5,
    (5, "Casual"): 5
}

print("Leave balances verified")


section("TEST 4: INVALID LEAVE BALANCE")

try:
    ConcurrencyService.recalculate_leave_balances([
        (2, "Annual", 5, 0, 10)
    ])
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Invalid leave balance accepted")


section("TEST 5: REVIEW REMINDER SWEEP")

reminders = ConcurrencyService.review_reminder_sweep(
    employees,
    due_employee_ids=[2, 4, 6, 8]
)

for reminder in reminders:
    print(
        "Employee:", reminder["employee_id"],
        "Manager:", reminder["manager_id"]
    )
    print("Message:", reminder["message"])

assert len(reminders) == 4
assert all(
    reminder["manager_id"] == 1
    for reminder in reminders
)

print("Review reminders verified")


section("TEST 6: PREPARE HR DASHBOARD DATA")

leave1 = LeaveRequest(
    leave_id=101,
    employee=employees[1],
    leave_type="Annual",
    start_date=date(2026, 12, 15),
    end_date=date(2026, 12, 17)
)

leave2 = LeaveRequest(
    leave_id=102,
    employee=employees[2],
    leave_type="Sick",
    start_date=date(2026, 12, 20),
    end_date=date(2026, 12, 21)
)

leave3 = LeaveRequest(
    leave_id=103,
    employee=employees[3],
    leave_type="Casual",
    start_date=date(2026, 12, 22),
    end_date=date(2026, 12, 23),
    status="Approved"
)

reviews = [
    PerformanceReview(
        review_id=1,
        employee=employees[1],
        reviewer=manager,
        review_date=date(2026, 12, 1),
        rating=4,
        comments="Good"
    ),
    PerformanceReview(
        review_id=2,
        employee=employees[2],
        reviewer=manager,
        review_date=date(2026, 12, 2),
        rating=5,
        comments="Excellent"
    )
]

for review in reviews:
    review.submit()

print("Dashboard sample data prepared")


section("TEST 7: CONCURRENT HR DASHBOARD")

dashboard = ConcurrencyService.load_hr_dashboard(
    employees=employees,
    leave_requests=[leave1, leave2, leave3],
    reviews=reviews,
    payroll_records=parallel["records"]
)

print("Total Employees:", dashboard["headcount"])
print("Pending Leave:", dashboard["pending_leave"])
print(
    "Review Completion:",
    dashboard["review_completion_rate"],
    "%"
)
print("Payroll Status:", dashboard["payroll"]["status"])
print(
    "Payroll Records:",
    dashboard["payroll"]["record_count"]
)
print(
    "Payroll Total:",
    dashboard["payroll"]["total_net_pay"]
)

assert dashboard["headcount"] == 12
assert dashboard["pending_leave"] == 2
assert dashboard["review_completion_rate"] == 16.67
assert dashboard["payroll"]["status"] == "Ready"
assert dashboard["payroll"]["record_count"] == 12

print("HR dashboard verified")


section("TEST 8: EMPTY COLLECTIONS")

empty_balances = (
    ConcurrencyService.recalculate_leave_balances([])
)

empty_reminders = (
    ConcurrencyService.review_reminder_sweep([], [])
)

empty_dashboard = (
    ConcurrencyService.load_hr_dashboard(
        employees=[],
        leave_requests=[],
        reviews=[],
        payroll_records=[]
    )
)

assert empty_balances == {}
assert empty_reminders == []
assert empty_dashboard["headcount"] == 0
assert empty_dashboard["pending_leave"] == 0
assert empty_dashboard["review_completion_rate"] == 0.0
assert empty_dashboard["payroll"]["status"] == "Ready"

print("Empty collection tests passed")


section("ALL CONCURRENCY TESTS PASSED")
