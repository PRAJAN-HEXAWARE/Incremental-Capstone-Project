# WorkHub – Employee and HR Management System

## Sprint 1: Database Design and Implementation

### Project Overview

WorkHub is a console-based Employee and HR Management System developed as part of the Hexaware case study.

The application is designed for Ferrovia Industrial Group, a manufacturing organization that needs a centralized system to manage employee information, departments, plant locations, leave requests, timesheets, payroll inputs, and performance reviews.

The project follows a four-sprint development approach using Python for application development and Microsoft SQL Server for database management.

**Sprint 1 focuses on designing, implementing, populating, and validating the relational database.**

## 1. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Database | Microsoft SQL Server |
| Database Management Tool | SQL Server Management Studio (SSMS) |
| Code Editor | Visual Studio Code |
| Version Control | Git |
| Database Name | WorkHubDB |
| Application Type | Console-Based Application |

## 2. Sprint 1 Objectives

The primary objectives of Sprint 1 are:

- Design a normalized relational database schema.
- Create the WorkHubDB database.
- Implement six database tables.
- Establish primary key and foreign key relationships.
- Apply database constraints for data integrity.
- Populate the database with sample records.
- Validate database constraints through SQL testing.
- Create an Entity Relationship (ER) diagram.
- Set up the Python project directory structure.
- Initialize Git and create the Sprint 1 milestone.

## 3. Database Design

The WorkHubDB database consists of six relational tables.

### 3.1 Plant

Stores information about manufacturing plant locations.

**Columns:**
- PlantID (Primary Key)
- PlantName
- City

### 3.2 Department

Stores department information and associates departments with plants.

**Columns:**
- DepartmentID (Primary Key)
- DepartmentName
- PlantID (Foreign Key)

### 3.3 Employee

Stores employee personal details, employment information, and reporting hierarchy.

**Columns:**
- EmployeeID (Primary Key)
- FirstName
- LastName
- Email (Unique)
- DepartmentID (Foreign Key)
- ManagerID (Self-Referencing Foreign Key)
- HireDate
- Salary

### 3.4 LeaveRequest

Stores employee leave applications and approval statuses.

**Columns:**
- LeaveID (Primary Key)
- EmployeeID (Foreign Key)
- LeaveType
- StartDate
- EndDate
- Status

### 3.5 Timesheet

Stores employee working hours and overtime details.

**Columns:**
- TimesheetID (Primary Key)
- EmployeeID (Foreign Key)
- WorkDate
- HoursWorked
- OvertimeHours

### 3.6 PerformanceReview

Stores employee performance evaluations.

**Columns:**
- ReviewID (Primary Key)
- EmployeeID (Foreign Key)
- ReviewerID (Foreign Key)
- ReviewDate
- Rating
- Comments

## 4. Database Relationships

The following relationships have been implemented:

| Parent Table | Child Table | Relationship |
|---|---|---|
| Plant | Department | One-to-Many |
| Department | Employee | One-to-Many |
| Employee | Employee | Self-Referencing |
| Employee | LeaveRequest | One-to-Many |
| Employee | Timesheet | One-to-Many |
| Employee | PerformanceReview | One-to-Many |
| Employee | PerformanceReview (ReviewerID) | One-to-Many |

These relationships maintain referential integrity and support employee reporting hierarchies.

## 5. Sample Data

The database was populated with synthetic test records.

| Table | Number of Records |
|---|---:|
| Plant | 50 |
| Department | 50 |
| Employee | 50 |
| LeaveRequest | 50 |
| Timesheet | 200 |
| PerformanceReview | 50 |
| **Total** | **450** |

The Timesheet table contains 200 records to satisfy the case study's high-volume sample data requirement.

The sample dataset is expanded for testing purposes and does not represent the actual size of the case-study organization.

## 6. Database Constraints

The following database constraints have been implemented:

**Primary Keys**
- Every table has an auto-generated identity-based primary key.

**Foreign Keys**
- Enforce relationships between employees, departments, plants, leave requests, timesheets, and performance reviews.

**Unique Constraint**
- Employee email addresses must be unique.

**Check Constraints**
- Employee salary cannot be negative.
- An employee cannot be their own manager.
- Leave end date cannot precede the start date.
- Hours worked must be between 0 and 24.
- Overtime hours cannot be negative.
- Performance ratings must be between 1 and 5.

**Default Constraints**
- Leave request status defaults to `Pending`.
- Overtime hours default to `0`.

## 7. Constraint Testing

Database constraint testing was performed using SQL Server transactions and rollback operations.

The following seven test scenarios were successfully validated:

| Test Scenario | Result |
|---|---|
| Duplicate employee email | Passed |
| Negative employee salary | Passed |
| Invalid department reference | Passed |
| Leave end date before start date | Passed |
| Working hours exceeding 24 | Passed |
| Performance rating exceeding 5 | Passed |
| Default leave status | Passed |

**Testing Summary:**
- Tests executed: 7
- Tests passed: 7
- Tests failed: 0
- Records remaining after testing: 450

The tests verified representative constraints without permanently modifying the database records.

## 8. Project Structure

```text
Work Hub/
│
├── dao/
│   └── __init__.py
│
├── entity/
│   └── __init__.py
│
├── exception/
│   └── __init__.py
│
├── main/
│   └── __init__.py
│
├── tests/
│   └── __init__.py
│
├── util/
│   └── __init__.py
│
├── sql/
│   ├── Create WorkHub.sql
│   ├── Create tables.sql
│   ├── Insert sample.sql
│   └── Verify Constraints.sql
│
└── README.md
```

The Python package folders have been initialized for subsequent development sprints.

## 9. SQL Scripts

| File | Description |
|---|---|
| Create WorkHub.sql | Creates the WorkHubDB database |
| Create tables.sql | Creates six tables with relationships and constraints |
| Insert sample.sql | Inserts 450 sample records |
| Verify Constraints.sql | Executes database constraint validation tests |

### Execution Order

Execute the SQL files in the following order using SSMS:

1. `Create WorkHub.sql`
2. `Create tables.sql`
3. `Insert sample.sql`
4. `Verify Constraints.sql`

**Note:** The scripts for creating tables and inserting sample data are intended for initial setup. Do not rerun them against an already populated database without reviewing their effects.

## 10. Version Control

Git is used for tracking project development.

**Repository Information:**
- Version Control System: Git
- Branch: `master`
- Sprint 1 Milestone Tag: `sprint-1`

The completed Sprint 1 implementation has been committed to the local Git repository.

## 11. Sprint 1 Deliverables

The following deliverables have been completed:

- [x] WorkHubDB database creation
- [x] Six relational database tables
- [x] Primary key and foreign key constraints
- [x] Database validation constraints
- [x] 450 sample database records
- [x] Initial database constraint testing
- [x] Entity Relationship diagram created in SSMS
- [x] Python project directory structure
- [x] SQL scripts organized
- [x] Local Git repository initialized
- [x] Sprint 1 Git commit
- [x] Git milestone tag `sprint-1`

## 12. Upcoming Sprints

**Sprint 2 – Object-Oriented Programming**

Implement Python entity classes, constructors, encapsulation, validation, inheritance, polymorphism, and domain behavior.

**Sprint 3 – Advanced Programming**

Implement service interfaces, domain operations, reports, custom exceptions, and concurrency scenarios.

**Sprint 4 – Database Connectivity, Testing and Integration**

Integrate Python with SQL Server using `pyodbc`, implement database operations, develop the menu-driven console application, and perform unit testing.

## 13. Sprint 1 Conclusion

Sprint 1 successfully established the database foundation for the WorkHub Employee and HR Management System.

The relational schema, constraints, sample data, and initial validation tests have been completed using Microsoft SQL Server and SSMS.

The project structure and version control repository are prepared for Python-based application development in the following sprints.

**Sprint 1 Status: Completed**

---

*WorkHub – Employee and HR Management System | Hexaware Case Study | Sprint 1*
