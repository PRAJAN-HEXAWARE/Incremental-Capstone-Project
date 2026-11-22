
USE WorkHubDB;
GO

SET XACT_ABORT ON;

BEGIN TRY
    BEGIN TRANSACTION;

    IF EXISTS (SELECT 1 FROM Plant)
       OR EXISTS (SELECT 1 FROM Department)
       OR EXISTS (SELECT 1 FROM Employee)
       OR EXISTS (SELECT 1 FROM LeaveRequest)
       OR EXISTS (SELECT 1 FROM Timesheet)
       OR EXISTS (SELECT 1 FROM PerformanceReview)
    BEGIN
        THROW 50001, 'Sample data already exists. Insertion cancelled.', 1;
    END;

    DECLARE @PlantIDs TABLE (
        RowNum INT PRIMARY KEY,
        PlantID INT
    );

    DECLARE @DepartmentIDs TABLE (
        RowNum INT PRIMARY KEY,
        DepartmentID INT
    );

    DECLARE @EmployeeIDs TABLE (
        RowNum INT PRIMARY KEY,
        EmployeeID INT
    );

    DECLARE @i INT = 1;
    DECLARE @NewID INT;
    DECLARE @PlantID INT;
    DECLARE @DepartmentID INT;
    DECLARE @EmployeeID INT;
    DECLARE @ManagerID INT;

    WHILE @i <= 50
    BEGIN
        INSERT INTO Plant (PlantName, City)
        VALUES (
            CONCAT('Manufacturing Plant ', @i),
            CASE (@i - 1) % 10
                WHEN 0 THEN 'Chennai'
                WHEN 1 THEN 'Bengaluru'
                WHEN 2 THEN 'Hyderabad'
                WHEN 3 THEN 'Mumbai'
                WHEN 4 THEN 'Pune'
                WHEN 5 THEN 'Coimbatore'
                WHEN 6 THEN 'Salem'
                WHEN 7 THEN 'Delhi'
                WHEN 8 THEN 'Kolkata'
                ELSE 'Kochi'
            END
        );

        SET @NewID = SCOPE_IDENTITY();

        INSERT INTO @PlantIDs
        VALUES (@i, @NewID);

        SET @i = @i + 1;
    END;

    SET @i = 1;

    WHILE @i <= 50
    BEGIN
        SELECT @PlantID = PlantID
        FROM @PlantIDs
        WHERE RowNum = @i;

        INSERT INTO Department (DepartmentName, PlantID)
        VALUES (
            CONCAT(
                CASE (@i - 1) % 10
                    WHEN 0 THEN 'Human Resources'
                    WHEN 1 THEN 'Finance'
                    WHEN 2 THEN 'Information Technology'
                    WHEN 3 THEN 'Production'
                    WHEN 4 THEN 'Quality Assurance'
                    WHEN 5 THEN 'Maintenance'
                    WHEN 6 THEN 'Operations'
                    WHEN 7 THEN 'Logistics'
                    WHEN 8 THEN 'Research'
                    ELSE 'Administration'
                END,
                ' - Unit ', @i
            ),
            @PlantID
        );

        SET @NewID = SCOPE_IDENTITY();

        INSERT INTO @DepartmentIDs
        VALUES (@i, @NewID);

        SET @i = @i + 1;
    END;

    SET @i = 1;

    WHILE @i <= 50
    BEGIN
        SELECT @DepartmentID = DepartmentID
        FROM @DepartmentIDs
        WHERE RowNum = @i;

        SET @ManagerID = NULL;

        IF @i > 1
        BEGIN
            SELECT @ManagerID = EmployeeID
            FROM @EmployeeIDs
            WHERE RowNum = 1;
        END;

        INSERT INTO Employee (
            FirstName,
            LastName,
            Email,
            DepartmentID,
            ManagerID,
            HireDate,
            Salary
        )
        VALUES (
            CONCAT('Employee', @i),
            CONCAT('WorkHub', @i),
            CONCAT('employee', @i, '@workhub.com'),
            @DepartmentID,
            @ManagerID,
            DATEADD(DAY, (@i - 1) * 20, '2020-01-01'),
            30000 + (@i * 1500)
        );

        SET @NewID = SCOPE_IDENTITY();

        INSERT INTO @EmployeeIDs
        VALUES (@i, @NewID);

        SET @i = @i + 1;
    END;

    SET @i = 1;

    WHILE @i <= 50
    BEGIN
        SELECT @EmployeeID = EmployeeID
        FROM @EmployeeIDs
        WHERE RowNum = @i;

        INSERT INTO LeaveRequest (
            EmployeeID,
            LeaveType,
            StartDate,
            EndDate,
            Status
        )
        VALUES (
            @EmployeeID,
            CASE @i % 4
                WHEN 0 THEN 'Annual'
                WHEN 1 THEN 'Sick'
                WHEN 2 THEN 'Casual'
                ELSE 'Personal'
            END,
            DATEADD(DAY, @i * 3, '2026-01-01'),
            DATEADD(DAY, @i * 3 + 2, '2026-01-01'),
            CASE @i % 3
                WHEN 0 THEN 'Approved'
                WHEN 1 THEN 'Pending'
                ELSE 'Rejected'
            END
        );

        SET @i = @i + 1;
    END;

    SET @i = 1;

    WHILE @i <= 200
    BEGIN
        SELECT @EmployeeID = EmployeeID
        FROM @EmployeeIDs
        WHERE RowNum = ((@i - 1) % 50) + 1;

        INSERT INTO Timesheet (
            EmployeeID,
            WorkDate,
            HoursWorked,
            OvertimeHours
        )
        VALUES (
            @EmployeeID,
            DATEADD(DAY, (@i - 1) / 50, '2026-10-01'),
            CAST(7 + (@i % 3) * 0.5 AS DECIMAL(4,2)),
            CAST((@i % 4) * 0.5 AS DECIMAL(4,2))
        );

        SET @i = @i + 1;
    END;

    SET @i = 1;

    WHILE @i <= 50
    BEGIN
        SELECT @EmployeeID = EmployeeID
        FROM @EmployeeIDs
        WHERE RowNum = @i;

        SET @ManagerID = NULL;

        IF @i > 1
        BEGIN
            SELECT @ManagerID = EmployeeID
            FROM @EmployeeIDs
            WHERE RowNum = 1;
        END;

        INSERT INTO PerformanceReview (
            EmployeeID,
            ReviewerID,
            ReviewDate,
            Rating,
            Comments
        )
        VALUES (
            @EmployeeID,
            @ManagerID,
            DATEADD(DAY, @i, '2026-09-01'),
            1 + (@i % 5),
            CONCAT('Performance review for employee ', @i)
        );

        SET @i = @i + 1;
    END;

    COMMIT TRANSACTION;

    PRINT 'Sample data inserted successfully.';

END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;

    THROW;
END CATCH;
GO

SELECT 'Plant' AS TableName, COUNT(*) AS TotalRecords FROM Plant
UNION ALL
SELECT 'Department', COUNT(*) FROM Department
UNION ALL
SELECT 'Employee', COUNT(*) FROM Employee
UNION ALL
SELECT 'LeaveRequest', COUNT(*) FROM LeaveRequest
UNION ALL
SELECT 'Timesheet', COUNT(*) FROM Timesheet
UNION ALL
SELECT 'PerformanceReview', COUNT(*) FROM PerformanceReview;
