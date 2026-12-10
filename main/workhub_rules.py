
from decimal import Decimal


def validate_record(table, data, service=None, record_id=None):
    old = (
        service.get_by_id(record_id)
        if service is not None and record_id is not None
        else None
    )

    merged = dict(old or {})
    merged.update(data)

    if table == "Employee":
        salary = merged.get("Salary")

        if salary is not None and Decimal(salary) < 0:
            raise ValueError("Salary cannot be negative")

        manager_id = merged.get("ManagerID")

        if (
            record_id is not None
            and manager_id == record_id
        ):
            raise ValueError("Employee cannot manage themselves")

        if manager_id is not None and service is not None:
            visited = (
                {record_id}
                if record_id is not None
                else set()
            )

            while manager_id is not None:
                if manager_id in visited:
                    raise ValueError("Circular reporting detected")

                visited.add(manager_id)
                manager = service.get_by_id(manager_id)

                if manager is None:
                    raise ValueError("Manager does not exist")

                manager_id = manager.get("ManagerID")

        email = merged.get("Email")

        if email and service is not None:
            for employee in service.get_all():
                if (
                    employee["EmployeeID"] != record_id
                    and employee.get("Email")
                    and employee["Email"].lower() == email.lower()
                ):
                    raise ValueError("Employee email already exists")

    elif table == "LeaveRequest":
        start = merged.get("StartDate")
        end = merged.get("EndDate")
        employee_id = merged.get("EmployeeID")

        if start is None or end is None:
            raise ValueError("Leave dates are required")

        if start > end:
            raise ValueError("Leave start date exceeds end date")

        status = merged.get("Status") or "Pending"

        if status not in ("Pending", "Rejected"):
            raise ValueError(
                "Leave approval requires an authorized workflow"
            )

        if old and old.get("Status") != "Pending":
            raise ValueError(
                "Only pending leave requests can be edited"
            )

        if service is not None and employee_id is not None:
            for leave in service.get_all():
                if leave["LeaveID"] == record_id:
                    continue

                if (
                    leave.get("EmployeeID") == employee_id
                    and leave.get("Status") == "Approved"
                    and leave.get("StartDate") is not None
                    and leave.get("EndDate") is not None
                    and start <= leave["EndDate"]
                    and end >= leave["StartDate"]
                ):
                    raise ValueError(
                        "Leave overlaps an approved request"
                    )

    elif table == "Timesheet":
        hours = merged.get("HoursWorked")
        overtime = merged.get("OvertimeHours")

        hours = Decimal(
            hours if hours is not None else 0
        )
        overtime = Decimal(
            overtime if overtime is not None else 0
        )

        if hours < 0 or overtime < 0:
            raise ValueError("Working hours cannot be negative")

        if hours + overtime > 24:
            raise ValueError("Total hours cannot exceed 24")

    elif table == "PerformanceReview":
        if old is not None:
            raise ValueError(
                "Submitted reviews cannot be modified"
            )

        rating = merged.get("Rating")

        if rating is None or (
            not isinstance(rating, int)
            or not 1 <= rating <= 5
        ):
            raise ValueError("Rating must be between 1 and 5")

        employee_id = merged.get("EmployeeID")
        reviewer_id = merged.get("ReviewerID")
        review_date = merged.get("ReviewDate")

        if (
            employee_id is None
            or reviewer_id is None
            or review_date is None
        ):
            raise ValueError(
                "Employee, reviewer and review date are required"
            )

        if employee_id == reviewer_id:
            raise ValueError(
                "Employees cannot review themselves"
            )

        if service is not None:
            for review in service.get_all():
                existing_date = review.get("ReviewDate")

                if (
                    review.get("EmployeeID") == employee_id
                    and existing_date is not None
                    and existing_date.year == review_date.year
                ):
                    raise ValueError(
                        "Duplicate annual performance review"
                    )


def validate_delete(table, record):
    if table == "PerformanceReview":
        raise ValueError(
            "Performance reviews cannot be deleted "
            "through the console"
        )

    if table == "LeaveRequest":
        if record.get("Status") != "Pending":
            raise ValueError(
                "Only pending leave requests can be deleted"
            )
