
from collections import defaultdict
from datetime import date
from statistics import mean


class ReportGenerator:

    @staticmethod
    def get_departments_by_headcount(employees):
        counts = defaultdict(int)

        for employee in employees:
            counts[employee.department_id] += 1

        return sorted(
            counts.items(),
            key=lambda item: (-item[1], item[0])
        )

    @staticmethod
    def get_employees_on_leave_today(
        requests, today=None
    ):
        if today is None:
            today = date.today()

        return [
            request
            for request in requests
            if request.status == "Approved"
            and request.start_date is not None
            and request.end_date is not None
            and request.start_date <= today <= request.end_date
        ]

    @staticmethod
    def get_average_overtime_by_department(
        timesheets, dept_lookup
    ):
        overtime = defaultdict(list)

        for timesheet in timesheets:
            employee = timesheet.employee

            if employee is None:
                continue

            department_id = dept_lookup.get(
                employee.employee_id
            )

            if department_id is not None:
                overtime[department_id].append(
                    timesheet.overtime_hours
                )

        return {
            department_id: round(mean(hours), 2)
            for department_id, hours in sorted(
                overtime.items()
            )
        }

    @staticmethod
    def get_top_rated_employees(reviews, top_n):
        if top_n <= 0:
            return []

        ratings = defaultdict(list)

        for review in reviews:
            if review.employee is not None and review.rating is not None:
                ratings[review.employee.employee_id].append(
                    review.rating
                )

        averages = [
            (employee_id, round(mean(scores), 2))
            for employee_id, scores in ratings.items()
        ]

        averages.sort(
            key=lambda item: (-item[1], item[0])
        )

        return averages[:top_n]

    @staticmethod
    def get_pending_leave_approvals(
        requests, manager
    ):
        return [
            request
            for request in requests
            if request.status == "Pending"
            and request.employee is not None
            and request.employee.manager_id == manager.employee_id
            and request.employee.employee_id != manager.employee_id
        ]

    @staticmethod
    def get_salary_distribution_by_department(
        employees
    ):
        salaries = defaultdict(list)

        for employee in employees:
            salaries[employee.department_id].append(
                employee.salary
            )

        return {
            department_id: {
                "min": min(amounts),
                "max": max(amounts),
                "average": round(mean(amounts), 2)
            }
            for department_id, amounts in sorted(
                salaries.items()
            )
        }
