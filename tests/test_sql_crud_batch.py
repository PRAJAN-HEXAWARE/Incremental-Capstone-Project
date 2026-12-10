
from datetime import date
from uuid import uuid4

from dao.sql_crud_services import (
    SQLPlantService,
    SQLDepartmentService,
    SQLLeaveRequestService,
    SQLTimesheetService,
    SQLPerformanceReviewService
)
from util.db_connection import DBConnection


connection = DBConnection.get_connection()

services = [
    SQLPlantService(connection),
    SQLDepartmentService(connection),
    SQLLeaveRequestService(connection),
    SQLTimesheetService(connection),
    SQLPerformanceReviewService(connection)
]

plant, department, leave, timesheet, review = services

try:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT TOP 2 EmployeeID
        FROM dbo.Employee
        ORDER BY EmployeeID
    """)

    employees = [row[0] for row in cursor.fetchall()]

    assert len(employees) == 2, (
        "At least two existing employees are required"
    )

    employee_id, reviewer_id = employees
    cursor.close()

    unique = uuid4().hex[:8]

    test_cases = []

    print("TEST 1: PLANT CRUD")

    plant_id = plant.create({
        "PlantName": f"TestPlant_{unique}",
        "City": "Chennai"
    })

    assert plant.get_by_id(plant_id)["City"] == "Chennai"

    assert plant.update(plant_id, {"City": "Coimbatore"})

    assert plant.get_by_id(plant_id)["City"] == "Coimbatore"

    test_cases.append((plant, plant_id))
    print("Plant CRUD passed")


    print("\nTEST 2: DEPARTMENT CRUD")

    department_id = department.create({
        "DepartmentName": f"TestDept_{unique}",
        "PlantID": plant_id
    })

    assert department.get_by_id(department_id)["PlantID"] == plant_id

    assert department.update(
        department_id,
        {"DepartmentName": f"UpdatedDept_{unique}"}
    )

    assert department.get_by_id(
        department_id
    )["DepartmentName"] == f"UpdatedDept_{unique}"

    test_cases.append((department, department_id))
    print("Department CRUD passed")


    print("\nTEST 3: LEAVE REQUEST CRUD")

    leave_id = leave.create({
        "EmployeeID": employee_id,
        "LeaveType": "Casual",
        "StartDate": date(2098, 1, 10),
        "EndDate": date(2098, 1, 11),
        "Status": "Pending"
    })

    assert leave.get_by_id(leave_id)["Status"] == "Pending"

    assert leave.update(leave_id, {"Status": "Rejected"})

    assert leave.get_by_id(leave_id)["Status"] == "Rejected"

    test_cases.append((leave, leave_id))
    print("LeaveRequest CRUD passed")


    print("\nTEST 4: TIMESHEET CRUD")

    timesheet_id = timesheet.create({
        "EmployeeID": employee_id,
        "WorkDate": date(2097, 1, 10),
        "HoursWorked": 8,
        "OvertimeHours": 2
    })

    assert timesheet.get_by_id(
        timesheet_id
    )["HoursWorked"] == 8

    assert timesheet.update(
        timesheet_id,
        {"OvertimeHours": 1}
    )

    assert timesheet.get_by_id(
        timesheet_id
    )["OvertimeHours"] == 1

    test_cases.append((timesheet, timesheet_id))
    print("Timesheet CRUD passed")


    print("\nTEST 5: PERFORMANCE REVIEW CRUD")

    review_id = review.create({
        "EmployeeID": employee_id,
        "ReviewerID": reviewer_id,
        "ReviewDate": date(2099, 1, 10),
        "Rating": 4,
        "Comments": "SQL integration test"
    })

    assert review.get_by_id(review_id)["Rating"] == 4

    assert review.update(review_id, {"Rating": 5})

    assert review.get_by_id(review_id)["Rating"] == 5

    test_cases.append((review, review_id))
    print("PerformanceReview CRUD passed")


    print("\nTEST 6: READ ALL")

    for service in services:
        records = service.get_all()
        assert isinstance(records, list)
        assert len(records) > 0

        print(
            f"{service.table}: "
            f"{len(records)} records during test"
        )


    print("\nTEST 7: DELETE OPERATIONS")

    for service, record_id in reversed(test_cases):
        assert service.delete(record_id)

        assert service.get_by_id(record_id) is None

        print(f"{service.table}: deletion passed")


    print("\nALL SQL CRUD BATCH TESTS PASSED")

finally:
    connection.rollback()
    connection.close()
    print("\nTransaction rolled back")
    print("Database connection closed")
