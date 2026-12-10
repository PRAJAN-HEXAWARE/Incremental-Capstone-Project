
import unittest
from datetime import date
from decimal import Decimal

from util.db_connection import DBConnection
from dao.sql_crud_services import (
    SQLPlantService,
    SQLDepartmentService,
    SQLLeaveRequestService,
    SQLTimesheetService,
    SQLPerformanceReviewService
)
from main.workhub_console import validate_record


class TestSprint4Integration(unittest.TestCase):

    def setUp(self):
        self.connection = DBConnection.get_connection()

        self.plant = SQLPlantService(self.connection)
        self.department = SQLDepartmentService(self.connection)
        self.leave = SQLLeaveRequestService(self.connection)
        self.timesheet = SQLTimesheetService(self.connection)
        self.review = SQLPerformanceReviewService(self.connection)

        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT TOP 2 EmployeeID FROM dbo.Employee "
            "ORDER BY EmployeeID"
        )

        ids = [row[0] for row in cursor.fetchall()]
        cursor.close()

        self.assertGreaterEqual(len(ids), 2)
        self.employee_id, self.reviewer_id = ids

    def tearDown(self):
        self.connection.rollback()
        self.connection.close()

    def test_01_database_connection(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT DB_NAME()")
        self.assertEqual(cursor.fetchone()[0], "WorkHubDB")
        cursor.close()

    def test_02_read_existing_records(self):
        self.assertGreaterEqual(len(self.plant.get_all()), 50)
        self.assertGreaterEqual(len(self.department.get_all()), 50)

    def test_03_plant_crud(self):
        record_id = self.plant.create({
            "PlantName": "IntegrationTestPlant",
            "City": "Chennai"
        })

        self.assertEqual(
            self.plant.get_by_id(record_id)["City"],
            "Chennai"
        )

        self.assertTrue(
            self.plant.update(record_id, {"City": "Salem"})
        )

        self.assertEqual(
            self.plant.get_by_id(record_id)["City"],
            "Salem"
        )

        self.assertTrue(self.plant.delete(record_id))
        self.assertIsNone(self.plant.get_by_id(record_id))

    def test_04_department_crud(self):
        plant_id = self.plant.create({
            "PlantName": "TemporaryPlant",
            "City": "Chennai"
        })

        dept_id = self.department.create({
            "DepartmentName": "TemporaryDepartment",
            "PlantID": plant_id
        })

        self.assertEqual(
            self.department.get_by_id(dept_id)["PlantID"],
            plant_id
        )

        self.assertTrue(self.department.update(
            dept_id,
            {"DepartmentName": "UpdatedDepartment"}
        ))

        self.assertTrue(self.department.delete(dept_id))
        self.assertTrue(self.plant.delete(plant_id))

    def test_05_leave_crud(self):
        record_id = self.leave.create({
            "EmployeeID": self.employee_id,
            "LeaveType": "Casual",
            "StartDate": date(2098, 5, 1),
            "EndDate": date(2098, 5, 2),
            "Status": "Pending"
        })

        self.assertEqual(
            self.leave.get_by_id(record_id)["Status"],
            "Pending"
        )

        self.assertTrue(
            self.leave.update(record_id, {"Status": "Rejected"})
        )
        self.assertTrue(self.leave.delete(record_id))

    def test_06_timesheet_crud(self):
        record_id = self.timesheet.create({
            "EmployeeID": self.employee_id,
            "WorkDate": date(2098, 6, 1),
            "HoursWorked": 8,
            "OvertimeHours": 2
        })

        self.assertEqual(
            self.timesheet.get_by_id(record_id)["HoursWorked"],
            8
        )

        self.assertTrue(
            self.timesheet.update(record_id, {"OvertimeHours": 1})
        )
        self.assertTrue(self.timesheet.delete(record_id))

    def test_07_review_crud(self):
        record_id = self.review.create({
            "EmployeeID": self.employee_id,
            "ReviewerID": self.reviewer_id,
            "ReviewDate": date(2099, 2, 1),
            "Rating": 4,
            "Comments": "Integration test"
        })

        self.assertEqual(
            self.review.get_by_id(record_id)["Rating"],
            4
        )

        self.assertTrue(
            self.review.update(record_id, {"Rating": 5})
        )
        self.assertTrue(self.review.delete(record_id))

    def test_08_reject_negative_salary(self):
        with self.assertRaises(ValueError):
            validate_record(
                "Employee",
                {"Salary": Decimal("-100")},
                None
            )

    def test_09_reject_invalid_hours(self):
        with self.assertRaises(ValueError):
            validate_record(
                "Timesheet",
                {
                    "HoursWorked": Decimal("18"),
                    "OvertimeHours": Decimal("8")
                },
                None
            )

    def test_10_reject_invalid_leave_dates(self):
        with self.assertRaises(ValueError):
            validate_record(
                "LeaveRequest",
                {
                    "StartDate": date(2098, 7, 10),
                    "EndDate": date(2098, 7, 5)
                },
                None
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
