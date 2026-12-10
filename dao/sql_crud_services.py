
from util.db_connection import DBConnection


class SQLTableService:

    def __init__(self, table, primary_key, columns, connection=None):
        self.table = table
        self.primary_key = primary_key
        self.columns = set(columns)
        self.owns_connection = connection is None
        self.connection = (
            connection if connection is not None
            else DBConnection.get_connection()
        )

    def _validate(self, data):
        if not isinstance(data, dict) or not data:
            raise ValueError("A nonempty dictionary is required")

        invalid = set(data) - self.columns

        if invalid:
            raise ValueError(f"Invalid columns: {invalid}")

    def _save(self):
        if self.owns_connection:
            self.connection.commit()

    def _handle_error(self):
        if self.owns_connection:
            self.connection.rollback()

    @staticmethod
    def _as_dict(cursor, row):
        if row is None:
            return None

        names = [column[0] for column in cursor.description]
        return dict(zip(names, row))

    def create(self, data):
        self._validate(data)

        fields = list(data)
        names = ", ".join(f"[{field}]" for field in fields)
        placeholders = ", ".join("?" for _ in fields)

        sql = (
            f"INSERT INTO dbo.[{self.table}] ({names}) "
            f"OUTPUT INSERTED.[{self.primary_key}] "
            f"VALUES ({placeholders})"
        )

        cursor = self.connection.cursor()

        try:
            cursor.execute(sql, *[data[field] for field in fields])
            new_id = cursor.fetchone()[0]
            self._save()
            return new_id

        except Exception:
            self._handle_error()
            raise

        finally:
            cursor.close()

    def get_by_id(self, record_id):
        cursor = self.connection.cursor()

        try:
            cursor.execute(
                f"SELECT * FROM dbo.[{self.table}] "
                f"WHERE [{self.primary_key}] = ?",
                record_id
            )
            return self._as_dict(cursor, cursor.fetchone())

        finally:
            cursor.close()

    def get_all(self):
        cursor = self.connection.cursor()

        try:
            cursor.execute(
                f"SELECT * FROM dbo.[{self.table}] "
                f"ORDER BY [{self.primary_key}]"
            )

            return [
                self._as_dict(cursor, row)
                for row in cursor.fetchall()
            ]

        finally:
            cursor.close()

    def update(self, record_id, data):
        self._validate(data)

        fields = list(data)
        assignments = ", ".join(
            f"[{field}] = ?" for field in fields
        )

        sql = (
            f"UPDATE dbo.[{self.table}] "
            f"SET {assignments} "
            f"WHERE [{self.primary_key}] = ?"
        )

        values = [data[field] for field in fields]
        values.append(record_id)

        cursor = self.connection.cursor()

        try:
            cursor.execute(sql, *values)
            updated = cursor.rowcount > 0
            self._save()
            return updated

        except Exception:
            self._handle_error()
            raise

        finally:
            cursor.close()

    def delete(self, record_id):
        cursor = self.connection.cursor()

        try:
            cursor.execute(
                f"DELETE FROM dbo.[{self.table}] "
                f"WHERE [{self.primary_key}] = ?",
                record_id
            )

            deleted = cursor.rowcount > 0
            self._save()
            return deleted

        except Exception:
            self._handle_error()
            raise

        finally:
            cursor.close()

    def close_connection(self):
        if self.owns_connection:
            self.connection.close()


class SQLPlantService(SQLTableService):

    def __init__(self, connection=None):
        super().__init__(
            "Plant",
            "PlantID",
            ["PlantName", "City"],
            connection
        )


class SQLDepartmentService(SQLTableService):

    def __init__(self, connection=None):
        super().__init__(
            "Department",
            "DepartmentID",
            ["DepartmentName", "PlantID"],
            connection
        )


class SQLLeaveRequestService(SQLTableService):

    def __init__(self, connection=None):
        super().__init__(
            "LeaveRequest",
            "LeaveID",
            [
                "EmployeeID",
                "LeaveType",
                "StartDate",
                "EndDate",
                "Status"
            ],
            connection
        )


class SQLTimesheetService(SQLTableService):

    def __init__(self, connection=None):
        super().__init__(
            "Timesheet",
            "TimesheetID",
            [
                "EmployeeID",
                "WorkDate",
                "HoursWorked",
                "OvertimeHours"
            ],
            connection
        )


class SQLPerformanceReviewService(SQLTableService):

    def __init__(self, connection=None):
        super().__init__(
            "PerformanceReview",
            "ReviewID",
            [
                "EmployeeID",
                "ReviewerID",
                "ReviewDate",
                "Rating",
                "Comments"
            ],
            connection
        )
