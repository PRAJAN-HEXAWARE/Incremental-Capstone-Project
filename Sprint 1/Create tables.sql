
USE WorkHubDB;
GO

CREATE TABLE Plant (
    PlantID INT IDENTITY(1,1) PRIMARY KEY,
    PlantName NVARCHAR(100),
    City NVARCHAR(50)
);

CREATE TABLE Department (
    DepartmentID INT IDENTITY(1,1) PRIMARY KEY,
    DepartmentName NVARCHAR(100),
    PlantID INT,
    CONSTRAINT FK_Department_Plant
        FOREIGN KEY (PlantID) REFERENCES Plant(PlantID)
);

CREATE TABLE Employee (
    EmployeeID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50),
    LastName NVARCHAR(50),
    Email NVARCHAR(100) UNIQUE,
    DepartmentID INT,
    ManagerID INT,
    HireDate DATE,
    Salary DECIMAL(12,2),
    CONSTRAINT CK_Employee_Salary
        CHECK (Salary >= 0),
    CONSTRAINT FK_Employee_Department
        FOREIGN KEY (DepartmentID) REFERENCES Department(DepartmentID),
    CONSTRAINT FK_Employee_Manager
        FOREIGN KEY (ManagerID) REFERENCES Employee(EmployeeID),
    CONSTRAINT CK_Employee_Manager
        CHECK (ManagerID IS NULL OR ManagerID <> EmployeeID)
);

CREATE TABLE LeaveRequest (
    LeaveID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT,
    LeaveType NVARCHAR(30),
    StartDate DATE,
    EndDate DATE,
    Status NVARCHAR(20) DEFAULT 'Pending',
    CONSTRAINT FK_LeaveRequest_Employee
        FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID),
    CONSTRAINT CK_LeaveRequest_Dates
        CHECK (EndDate >= StartDate)
);

CREATE TABLE Timesheet (
    TimesheetID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT,
    WorkDate DATE,
    HoursWorked DECIMAL(4,2),
    OvertimeHours DECIMAL(4,2) DEFAULT 0,
    CONSTRAINT FK_Timesheet_Employee
        FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID),
    CONSTRAINT CK_Timesheet_Hours
        CHECK (HoursWorked >= 0 AND HoursWorked <= 24),
    CONSTRAINT CK_Timesheet_Overtime
        CHECK (OvertimeHours >= 0)
);

CREATE TABLE PerformanceReview (
    ReviewID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT,
    ReviewerID INT,
    ReviewDate DATE,
    Rating INT,
    Comments NVARCHAR(500),
    CONSTRAINT FK_PerformanceReview_Employee
        FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID),
    CONSTRAINT FK_PerformanceReview_Reviewer
        FOREIGN KEY (ReviewerID) REFERENCES Employee(EmployeeID),
    CONSTRAINT CK_PerformanceReview_Rating
        CHECK (Rating BETWEEN 1 AND 5)
);
GO

SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_CATALOG = 'WorkHubDB'
AND TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;
