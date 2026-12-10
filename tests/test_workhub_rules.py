
import unittest

from datetime import date
from decimal import Decimal

from main.workhub_rules import (
    validate_record,
    validate_delete
)


class FakeService:

    def __init__(self, records=None):
        self.records = records or {}

    def get_by_id(self, record_id):
        return self.records.get(record_id)

    def get_all(self):
        return list(self.records.values())


class TestWorkHubRules(unittest.TestCase):

    def test_negative_salary(self):
        with self.assertRaises(ValueError):
            validate_record(
                "Employee",
                {"Salary": Decimal("-500")}
            )

    def test_self_management(self):
        service = FakeService({
            1: {"EmployeeID": 1, "ManagerID": None}
        })

        with self.assertRaises(ValueError):
            validate_record(
                "Employee",
                {"ManagerID": 1},
                service,
                record_id=1
            )

    def test_circular_reporting(self):
        service = FakeService({
            1: {"EmployeeID": 1, "ManagerID": None},
            2: {"EmployeeID": 2, "ManagerID": 1},
            3: {"EmployeeID": 3, "ManagerID": 2}
        })

        with self.assertRaises(ValueError):
            validate_record(
                "Employee",
                {"ManagerID": 3},
                service,
                record_id=1
            )

    def test_invalid_leave_dates(self):
        with self.assertRaises(ValueError):
            validate_record(
                "LeaveRequest",
                {
                    "StartDate": date(2027, 3, 10),
                    "EndDate": date(2027, 3, 5)
                }
            )

    def test_approved_leave_overlap(self):
        service = FakeService({
            1: {
                "LeaveID": 1,
                "EmployeeID": 10,
                "Status": "Approved",
                "StartDate": date(2027, 4, 10),
                "EndDate": date(2027, 4, 12)
            }
        })

        with self.assertRaises(ValueError):
            validate_record(
                "LeaveRequest",
                {
                    "EmployeeID": 10,
                    "StartDate": date(2027, 4, 11),
                    "EndDate": date(2027, 4, 13),
                    "Status": "Pending"
                },
                service
            )

    def test_excessive_hours(self):
        with self.assertRaises(ValueError):
            validate_record(
                "Timesheet",
                {
                    "HoursWorked": Decimal("20"),
                    "OvertimeHours": Decimal("6")
                }
            )

    def test_duplicate_review(self):
        service = FakeService({
            1: {
                "ReviewID": 1,
                "EmployeeID": 10,
                "ReviewDate": date(2027, 1, 15)
            }
        })

        with self.assertRaises(ValueError):
            validate_record(
                "PerformanceReview",
                {
                    "EmployeeID": 10,
                    "ReviewerID": 20,
                    "ReviewDate": date(2027, 11, 15),
                    "Rating": 4
                },
                service
            )

    def test_restrict_review_deletion(self):
        with self.assertRaises(ValueError):
            validate_delete(
                "PerformanceReview",
                {"ReviewID": 1}
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
