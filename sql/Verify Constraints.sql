
USE WorkHubDB;
GO

SET NOCOUNT ON;

DECLARE @Tests TABLE (
    TestName NVARCHAR(100),
    Result NVARCHAR(20),
    Details NVARCHAR(300)
);

DECLARE @EmployeeID INT;
DECLARE @DepartmentID INT;
DECLARE @OriginalEmail NVARCHAR(100);

SELECT TOP 1
    @EmployeeID = EmployeeID,
    @DepartmentID = DepartmentID,
    @OriginalEmail = Email
FROM Employee
ORDER BY EmployeeID;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO Employee (
        FirstName, LastName, Email,
        DepartmentID, HireDate, Salary
    )
    VALUES (
        'Test', 'Duplicate', @OriginalEmail,
        @DepartmentID, '2026-01-01', 45000
    );

    INSERT INTO @Tests VALUES (
        'Duplicate Email',
        'FAILED',
        'Duplicate email was accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Duplicate Email',
        'PASSED',
        'UNIQUE constraint rejected duplicate email'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO Employee (
        FirstName, LastName, Email,
        DepartmentID, HireDate, Salary
    )
    VALUES (
        'Test', 'Salary', 'negative_salary@test.com',
        @DepartmentID, '2026-01-01', -5000
    );

    INSERT INTO @Tests VALUES (
        'Negative Salary',
        'FAILED',
        'Negative salary was accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Negative Salary',
        'PASSED',
        'CHECK constraint rejected negative salary'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO Employee (
        FirstName, LastName, Email,
        DepartmentID, HireDate, Salary
    )
    VALUES (
        'Test', 'Department', 'invalid_dept@test.com',
        -999, '2026-01-01', 40000
    );

    INSERT INTO @Tests VALUES (
        'Invalid Department FK',
        'FAILED',
        'Invalid department was accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Invalid Department FK',
        'PASSED',
        'FOREIGN KEY rejected invalid department'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO LeaveRequest (
        EmployeeID, LeaveType,
        StartDate, EndDate
    )
    VALUES (
        @EmployeeID, 'Annual',
        '2026-12-20', '2026-12-10'
    );

    INSERT INTO @Tests VALUES (
        'Invalid Leave Dates',
        'FAILED',
        'Invalid date range was accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Invalid Leave Dates',
        'PASSED',
        'CHECK constraint rejected invalid dates'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO Timesheet (
        EmployeeID, WorkDate, HoursWorked
    )
    VALUES (
        @EmployeeID, '2026-11-01', 25
    );

    INSERT INTO @Tests VALUES (
        'Hours Greater Than 24',
        'FAILED',
        'Invalid working hours were accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Hours Greater Than 24',
        'PASSED',
        'CHECK constraint rejected hours above 24'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO PerformanceReview (
        EmployeeID, ReviewDate,
        Rating, Comments
    )
    VALUES (
        @EmployeeID, '2026-10-01',
        6, 'Invalid rating test'
    );

    INSERT INTO @Tests VALUES (
        'Rating Greater Than 5',
        'FAILED',
        'Invalid rating was accepted'
    );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Rating Greater Than 5',
        'PASSED',
        'CHECK constraint rejected rating above 5'
    );
END CATCH;

BEGIN TRY
    BEGIN TRANSACTION;

    INSERT INTO LeaveRequest (
        EmployeeID, LeaveType,
        StartDate, EndDate
    )
    VALUES (
        @EmployeeID, 'Casual',
        '2026-12-01', '2026-12-02'
    );

    IF EXISTS (
        SELECT 1
        FROM LeaveRequest
        WHERE EmployeeID = @EmployeeID
          AND LeaveType = 'Casual'
          AND StartDate = '2026-12-01'
          AND Status = 'Pending'
    )
        INSERT INTO @Tests VALUES (
            'Default Leave Status',
            'PASSED',
            'Default status is Pending'
        );
    ELSE
        INSERT INTO @Tests VALUES (
            'Default Leave Status',
            'FAILED',
            'Default status is incorrect'
        );

    ROLLBACK TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;

    INSERT INTO @Tests VALUES (
        'Default Leave Status',
        'FAILED',
        ERROR_MESSAGE()
    );
END CATCH;

SELECT TestName, Result, Details
FROM @Tests;

SELECT
    (SELECT COUNT(*) FROM Plant) +
    (SELECT COUNT(*) FROM Department) +
    (SELECT COUNT(*) FROM Employee) +
    (SELECT COUNT(*) FROM LeaveRequest) +
    (SELECT COUNT(*) FROM Timesheet) +
    (SELECT COUNT(*) FROM PerformanceReview)
    AS TotalRecordsAfterTesting;
