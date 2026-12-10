
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from decimal import Decimal
from time import perf_counter, sleep

from entity.payroll_record import PayrollRecord


class ConcurrencyService:

    @staticmethod
    def calculate_monthly_payroll(
        employees,
        deductions=None,
        workers=4,
        delay=0.03,
        concurrent=True
    ):
        deductions = deductions or {}
        employees = list(employees)

        def calculate(employee):
            sleep(delay)

            return PayrollRecord(
                payroll_id=employee.employee_id,
                employee=employee,
                gross_pay=employee.salary,
                deductions=deductions.get(
                    employee.employee_id, 0
                )
            )

        started_at = datetime.now().isoformat(
            timespec="seconds"
        )
        start = perf_counter()

        if concurrent:
            with ThreadPoolExecutor(
                max_workers=workers
            ) as executor:
                records = list(
                    executor.map(calculate, employees)
                )
        else:
            records = [
                calculate(employee)
                for employee in employees
            ]

        elapsed = perf_counter() - start

        finished_at = datetime.now().isoformat(
            timespec="seconds"
        )

        return {
            "records": records,
            "total_net_pay": sum(
                (record.net_pay for record in records),
                Decimal("0.00")
            ),
            "elapsed_seconds": elapsed,
            "started_at": started_at,
            "finished_at": finished_at
        }

    @staticmethod
    def recalculate_leave_balances(
        balance_records,
        workers=4,
        delay=0.02
    ):
        records = list(balance_records)

        def recalculate(record):
            sleep(delay)

            employee_id, leave_type, opening, accrued, used = (
                record
            )

            if min(opening, accrued, used) < 0:
                raise ValueError(
                    "Leave balance values cannot be negative"
                )

            remaining = opening + accrued - used

            if remaining < 0:
                raise ValueError(
                    "Leave usage exceeds available balance"
                )

            return (
                (employee_id, leave_type),
                remaining
            )

        with ThreadPoolExecutor(
            max_workers=workers
        ) as executor:
            results = list(
                executor.map(recalculate, records)
            )

        if len(dict(results)) != len(results):
            raise ValueError(
                "Duplicate employee leave balance record"
            )

        return dict(results)

    @staticmethod
    def review_reminder_sweep(
        employees,
        due_employee_ids,
        workers=4,
        delay=0.02
    ):
        due_ids = set(due_employee_ids)

        due_employees = [
            employee
            for employee in employees
            if employee.employee_id in due_ids
            and employee.manager_id is not None
        ]

        def prepare_reminder(employee):
            sleep(delay)

            return {
                "employee_id": employee.employee_id,
                "manager_id": employee.manager_id,
                "message": (
                    f"Performance review due for "
                    f"{employee.first_name} "
                    f"{employee.last_name}"
                ).strip()
            }

        with ThreadPoolExecutor(
            max_workers=workers
        ) as executor:
            reminders = list(
                executor.map(
                    prepare_reminder,
                    due_employees
                )
            )

        return reminders

    @staticmethod
    def load_hr_dashboard(
        employees,
        leave_requests,
        reviews,
        payroll_records,
        delay=0.02
    ):
        employees = list(employees)
        leave_requests = list(leave_requests)
        reviews = list(reviews)
        payroll_records = list(payroll_records)

        def headcount():
            sleep(delay)
            return len(employees)

        def pending_leaves():
            sleep(delay)
            return sum(
                request.status == "Pending"
                for request in leave_requests
            )

        def review_completion():
            sleep(delay)

            employee_ids = {
                employee.employee_id
                for employee in employees
            }

            reviewed_ids = {
                review.employee.employee_id
                for review in reviews
                if review.employee is not None
                and review.employee.employee_id in employee_ids
                and review.submitted
            }

            if not employees:
                return 0.0

            return round(
                len(reviewed_ids) / len(employees) * 100,
                2
            )

        def payroll_status():
            sleep(delay)

            paid_ids = {
                record.employee.employee_id
                for record in payroll_records
                if record.employee is not None
            }

            employee_ids = {
                employee.employee_id
                for employee in employees
            }

            return {
                "status": (
                    "Ready"
                    if paid_ids == employee_ids
                    else "Incomplete"
                ),
                "record_count": len(payroll_records),
                "total_net_pay": sum(
                    (
                        record.net_pay
                        for record in payroll_records
                    ),
                    Decimal("0.00")
                )
            }

        jobs = {
            "headcount": headcount,
            "pending_leave": pending_leaves,
            "review_completion_rate": review_completion,
            "payroll": payroll_status
        }

        with ThreadPoolExecutor(
            max_workers=4
        ) as executor:
            futures = {
                name: executor.submit(function)
                for name, function in jobs.items()
            }

            dashboard = {
                name: future.result()
                for name, future in futures.items()
            }

        return dashboard
