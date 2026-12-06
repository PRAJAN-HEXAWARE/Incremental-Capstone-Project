
from datetime import date

from entity.employee import Employee
from entity.manager import Manager
from entity.department import Department
from entity.plant import Plant
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview
from entity.payroll_record import PayrollRecord


def section(title):
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)


def main():
    section("WORKHUB - SPRINT 2 OOP DEMONSTRATION")

    section("1. PLANT AND DEPARTMENT")

    plant = Plant(
        plant_id=1,
        plant_name="Chennai Manufacturing Plant",
        city="Chennai"
    )

    department = Department(
        department_id=10,
        department_name="Information Technology",
        plant_id=plant.plant_id
    )

    plant.display_details()
    print()
    department.display_details()

    section("2. EMPLOYEE AND MANAGER OBJECTS")

    manager = Manager(
        employee_id=1,
        first_name="Arun",
        last_name="Kumar",
        email="arun@workhub.com",
        department_id=10,
        salary=85000
    )

    employee1 = Employee(
        employee_id=2,
        first_name="Rahul",
        last_name="Sharma",
        email="rahul@workhub.com",
        department_id=10,
        salary=45000
    )

    employee2 = Employee(
        employee_id=3,
        first_name="Priya",
        last_name="Ravi",
        email="priya@workhub.com",
        department_id=10,
        salary=50000
    )

    department.add_employee(manager)
    department.add_employee(employee1)
    department.add_employee(employee2)

    manager.add_direct_report(employee1)
    manager.add_direct_report(employee2)

    print("Department:", department.department_name)
    print("Headcount:", department.headcount())
    print("Manager:", manager.first_name)
    print("Direct Reports:", len(manager.get_direct_reports()))

    section("3. INHERITANCE")

    print(
        "Manager inherits Employee:",
        isinstance(manager, Employee)
    )

    section("4. RUNTIME POLYMORPHISM")

    people = [employee1, manager, employee2]

    for person in people:
        print("\n-----------------------")
        person.display_details()

    section("5. ENCAPSULATION AND VALIDATION")

    try:
        employee1.salary = -5000
    except ValueError as error:
        print("Negative salary rejected:", error)

    try:
        employee1.manager_id = employee1.employee_id
    except ValueError as error:
        print("Self-management rejected:", error)

    print("Valid Employee Salary:", employee1.salary)

    section("6. LEAVE MANAGEMENT")

    leave = LeaveRequest(
        leave_id=101,
        employee=employee1,
        leave_type="Annual",
        start_date=date(2026, 12, 15),
        end_date=date(2026, 12, 17)
    )

    employee1.request_leave(leave)

    print("Leave Duration:", leave.calculate_days())
    print("Initial Status:", leave.status)

    manager.approve_leave(leave)

    print("Updated Status:", leave.status)

    try:
        overlapping_leave = LeaveRequest(
            leave_id=102,
            employee=employee1,
            leave_type="Casual",
            start_date=date(2026, 12, 16),
            end_date=date(2026, 12, 18)
        )

        employee1.request_leave(overlapping_leave)

    except ValueError as error:
        print("Overlapping Leave Rejected:", error)

    section("7. TIMESHEET MANAGEMENT")

    timesheet = Timesheet(
        timesheet_id=201,
        employee=employee1,
        work_date=date(2026, 12, 5),
        hours_worked=8,
        overtime_hours=2
    )

    timesheet.display_details()

    print("Hours Valid:", timesheet.validate_hours())

    try:
        timesheet.hours_worked = 25
    except ValueError as error:
        print("Invalid Hours Rejected:", error)

    section("8. PERFORMANCE REVIEW")

    review = PerformanceReview(
        review_id=301,
        employee=employee1,
        reviewer=manager,
        review_date=date(2026, 12, 6),
        rating=4,
        comments="Excellent teamwork and consistent performance"
    )

    manager.conduct_review(employee1)

    review.submit()
    review.display_details()

    try:
        review.rating = 6
    except ValueError as error:
        print("Invalid Rating Rejected:", error)

    section("9. PAYROLL CALCULATION")

    payroll = PayrollRecord(
        payroll_id=401,
        employee=employee1,
        gross_pay=50000,
        deductions=5000
    )

    payroll.display_details()

    print("Calculated Net Pay:", payroll.calculate_net_pay())

    section("10. OOP CONCEPT SUMMARY")

    print("Encapsulation        : Demonstrated")
    print("Inheritance          : Demonstrated")
    print("Polymorphism         : Demonstrated")
    print("Composition          : Demonstrated")
    print("Constructors         : Demonstrated")
    print("Getters and Setters  : Demonstrated")
    print("Business Validation  : Demonstrated")
    print("Collections          : Demonstrated")

    section("SPRINT 2 DEMONSTRATION COMPLETED")


if __name__ == "__main__":
    main()
