
from main.workhub_rules import validate_record, validate_delete

from datetime import date
from decimal import Decimal, InvalidOperation

import pyodbc

from dao.sql_crud_services import SQLTableService
from util.db_connection import DBConnection


TABLES = {
    "1": ("Plant", "PlantID", {
        "PlantName": "text",
        "City": "text"
    }),
    "2": ("Department", "DepartmentID", {
        "DepartmentName": "text",
        "PlantID": "int"
    }),
    "3": ("Employee", "EmployeeID", {
        "FirstName": "text",
        "LastName": "text",
        "Email": "text",
        "DepartmentID": "int",
        "ManagerID": "int",
        "HireDate": "date",
        "Salary": "decimal"
    }),
    "4": ("LeaveRequest", "LeaveID", {
        "EmployeeID": "int",
        "LeaveType": "text",
        "StartDate": "date",
        "EndDate": "date",
        "Status": "text"
    }),
    "5": ("Timesheet", "TimesheetID", {
        "EmployeeID": "int",
        "WorkDate": "date",
        "HoursWorked": "decimal",
        "OvertimeHours": "decimal"
    }),
    "6": ("PerformanceReview", "ReviewID", {
        "EmployeeID": "int",
        "ReviewerID": "int",
        "ReviewDate": "date",
        "Rating": "int",
        "Comments": "text"
    })
}


def convert_value(value, kind):
    if kind == "int":
        return int(value)
    if kind == "decimal":
        return Decimal(value)
    if kind == "date":
        return date.fromisoformat(value)
    return value.strip()


def read_fields(fields):
    data = {}

    for field, kind in fields.items():
        raw = input(
            f"{field} ({kind}, Enter to skip): "
        ).strip()

        if raw:
            data[field] = convert_value(raw, kind)

    return data





def display_record(record):
    if record is None:
        print("Record not found")
        return

    print("-" * 50)

    for key, value in record.items():
        print(f"{key}: {value}")

    print("-" * 50)


def perform_action(service, table, fields, action):
    if action == "1":
        data = read_fields(fields)

        if not data:
            print("No data supplied")
            return

        validate_record(table, data, service)

        record_id = service.create(data)
        print(f"Created successfully. ID: {record_id}")

    elif action == "2":
        record_id = int(input("Enter record ID: "))
        display_record(service.get_by_id(record_id))

    elif action == "3":
        records = service.get_all()

        print(f"\nTotal {table} records: {len(records)}")

        for record in records[:20]:
            display_record(record)

        if len(records) > 20:
            print("Showing first 20 records only")

    elif action == "4":
        record_id = int(input("Enter record ID: "))

        if service.get_by_id(record_id) is None:
            print("Record not found")
            return

        data = read_fields(fields)

        if not data:
            print("No changes supplied")
            return

        validate_record(table, data, service, record_id)

        if service.update(record_id, data):
            print("Record updated successfully")

    
    elif action == "5":
        record_id = int(input("Enter record ID: "))

        record = service.get_by_id(record_id)

        if record is None:
            print("Record not found")
            return

        validate_delete(table, record)
        display_record(record)

        confirm = input(
            "Type YES to confirm deletion: "
        ).strip()

        if confirm == "YES":
            if service.delete(record_id):
                print("Record deleted successfully")
        else:
            print("Deletion cancelled")



def table_menu(service, table, fields):
    while True:
        print(f"\n===== {table.upper()} MANAGEMENT =====")
        print("1. Add record")
        print("2. View record by ID")
        print("3. List records")
        print("4. Update record")
        print("5. Delete record")
        print("0. Back")

        choice = input("Select an option: ").strip()

        if choice == "0":
            return

        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid option")
            continue

        try:
            perform_action(service, table, fields, choice)

        except (
            ValueError,
            InvalidOperation,
            pyodbc.Error
        ) as error:
            print("Operation failed:", error)


def main():
    print("\nWELCOME TO WORKHUB")
    print("Employee and HR Management System")

    connection = DBConnection.get_connection()
    connection.autocommit = True

    try:
        while True:
            print("\n========== MAIN MENU ==========")

            for option, (table, _, _) in TABLES.items():
                print(f"{option}. {table} Management")

            print("0. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "0":
                print("Thank you for using WorkHub")
                break

            if choice not in TABLES:
                print("Invalid menu option")
                continue

            table, primary_key, fields = TABLES[choice]

            service = SQLTableService(
                table,
                primary_key,
                list(fields),
                connection
            )

            table_menu(service, table, fields)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
