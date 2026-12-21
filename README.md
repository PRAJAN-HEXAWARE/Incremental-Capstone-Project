# WorkHub — Employee and HR Management System

## Project Overview

WorkHub is a Python-based, console-driven Employee and HR Management System developed as an incremental capstone project.

The application connects to Microsoft SQL Server and supports persistent management of organizational and employee records.

## Technology Stack

- Python 3.13
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- pyodbc
- ODBC Driver 17 for SQL Server
- Visual Studio Code
- Git and GitHub

## Main Features

- Plant management
- Department management
- Employee management
- Leave request management
- Timesheet management
- Performance review management
- Database-backed CRUD operations
- Input validation and business-rule checks
- Custom exceptions
- Reporting functions
- Concurrency demonstrations
- Automated integration testing

## Database

Database name: `WorkHubDB`

Tables:

1. Plant
2. Department
3. Employee
4. LeaveRequest
5. Timesheet
6. PerformanceReview

The database was initially populated with 450 sample records.

## Project Structure

- `entity/` — Domain model classes
- `dao/` — Service interfaces and implementations
- `exception/` — Custom exception classes
- `util/` — Database configuration and connection utilities
- `resources/` — Database connection settings
- `main/` — Application entry points and business-rule validation
- `tests/` — Automated and integration tests

## Running the Application

Install the required Python package:

```powershell
python -m pip install pyodbc
```

Configure `resources/db.properties` with the local SQL Server instance and database name.

Start the application:

```powershell
python -m main.workhub_console
```

## Testing

Run the Sprint 3 regression suite:

```powershell
python -m tests.run_sprint3_regression
```

Run the Sprint 4 integration tests:

```powershell
python -m tests.test_sprint4_integration
python -m tests.test_workhub_rules
python -m tests.test_sql_crud_batch
```

## Sprint Milestones

- Sprint 1: Database design and SQL implementation
- Sprint 2: Python OOP and entity classes
- Sprint 3: Services, exceptions, reporting and concurrency
- Sprint 4: SQL Server integration, console application and testing

## Known Limitations

- Some HR business rules are enforced at the console layer rather than centrally in the database-backed services.
- The application does not yet provide a complete authenticated role-based approval workflow.
- Concurrent database updates require additional transaction-level protection.
- The generic SQL CRUD services return dictionaries rather than domain entity objects.

## Conclusion

WorkHub demonstrates object-oriented Python development, SQL Server integration, CRUD operations, validation, exception handling, concurrency concepts, and automated testing in a modular HR management application.
