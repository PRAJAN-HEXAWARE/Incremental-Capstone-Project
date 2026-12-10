
from datetime import date

from dao.report_generator import ReportGenerator
from entity.employee import Employee
from entity.manager import Manager
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview


manager = Manager(
    employee_id=100,
    first_name="Arun",
    last_name="Kumar",
    department_id=10,
    salary=80000
)

emp1 = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Sharma",
    department_id=10,
    manager_id=100,
    salary=40000
)

emp2 = Employee(
    employee_id=102,
    first_name="Priya",
    last_name="Ravi",
    department_id=10,
    manager_id=100,
    salary=50000
)

emp3 = Employee(
    employee_id=103,
    first_name="Kiran",
    last_name="Raj",
    department_id=20,
    salary=60000
)

employees = [manager, emp1, emp2, emp3]

print("TEST 1: DEPARTMENT HEADCOUNT")

headcounts = ReportGenerator.get_departments_by_headcount(
    employees
)

for department_id, count in headcounts:
    print("Department:", department_id, "Headcount:", count)

assert headcounts == [(10, 3), (20, 1)]


print("\nTEST 2: EMPLOYEES ON APPROVED LEAVE")

leave1 = LeaveRequest(
    leave_id=1,
    employee=emp1,
    leave_type="Annual",
    start_date=date(2026, 12, 10),
    end_date=date(2026, 12, 12),
    status="Approved"
)

leave2 = LeaveRequest(
    leave_id=2,
    employee=emp2,
    leave_type="Casual",
    start_date=date(2026, 12, 10),
    end_date=date(2026, 12, 11),
    status="Pending"
)

requests = [leave1, leave2]

on_leave = ReportGenerator.get_employees_on_leave_today(
    requests,
    today=date(2026, 12, 10)
)

for request in on_leave:
    print("Employee on leave:", request.employee.first_name)

assert len(on_leave) == 1
assert on_leave[0].employee.employee_id == 101


print("\nTEST 3: AVERAGE OVERTIME")

timesheets = [
    Timesheet(1, emp1, date(2026, 12, 1), 8, 2),
    Timesheet(2, emp2, date(2026, 12, 1), 8, 4),
    Timesheet(3, emp3, date(2026, 12, 1), 8, 1)
]

dept_lookup = {
    employee.employee_id: employee.department_id
    for employee in employees
}

overtime = (
    ReportGenerator.get_average_overtime_by_department(
        timesheets, dept_lookup
    )
)

for department_id, average in overtime.items():
    print("Department:", department_id, "Average:", average)

assert overtime == {10: 3, 20: 1}


print("\nTEST 4: TOP RATED EMPLOYEES")

reviews = [
    PerformanceReview(
        1, emp1, manager, date(2026, 12, 1), 5, "Excellent"
    ),
    PerformanceReview(
        2, emp2, manager, date(2026, 12, 1), 3, "Good"
    ),
    PerformanceReview(
        3, emp1, manager, date(2026, 12, 5), 4, "Very good"
    ),
    PerformanceReview(
        4, emp3, manager, date(2026, 12, 5), 4, "Good"
    )
]

top_employees = ReportGenerator.get_top_rated_employees(
    reviews, 2
)

for employee_id, rating in top_employees:
    print("Employee:", employee_id, "Average Rating:", rating)

assert top_employees == [(101, 4.5), (103, 4)]


print("\nTEST 5: PENDING LEAVE APPROVALS")

pending = ReportGenerator.get_pending_leave_approvals(
    requests, manager
)

for request in pending:
    print("Pending Employee:", request.employee.first_name)

assert len(pending) == 1
assert pending[0].employee.employee_id == 102


print("\nTEST 6: SALARY DISTRIBUTION")

salary_report = (
    ReportGenerator.get_salary_distribution_by_department(
        employees
    )
)

for department_id, details in salary_report.items():
    print("Department:", department_id)
    print("Minimum:", details["min"])
    print("Maximum:", details["max"])
    print("Average:", details["average"])

assert salary_report[10]["min"] == 40000
assert salary_report[10]["max"] == 80000
assert salary_report[10]["average"] == 56666.67
assert salary_report[20]["average"] == 60000


print("\nTEST 7: EMPTY COLLECTIONS")

assert ReportGenerator.get_departments_by_headcount([]) == []

assert ReportGenerator.get_employees_on_leave_today([]) == []

assert ReportGenerator.get_average_overtime_by_department(
    [], {}
) == {}

assert ReportGenerator.get_top_rated_employees([], 5) == []

assert ReportGenerator.get_top_rated_employees(
    reviews, 0
) == []

assert ReportGenerator.get_pending_leave_approvals(
    [], manager
) == []

assert ReportGenerator.get_salary_distribution_by_department(
    []
) == {}

print("All empty collection tests passed")


print("\nALL REPORT GENERATOR TESTS PASSED")
