
import pyodbc

from entity.employee import Employee
from util.db_connection import DBConnection


class SQLEmployeeService:

    def __init__(self, connection=None):
        self._owns_connection = connection is None
        self.connection = (
            connection
            if connection is not None
            else DBConnection.get_connection()
        )

    def _save(self):
        if self._owns_connection:
            self.connection.commit()

    def _to_employee(self, row):
        if row is None:
            return None

        return Employee(
            employee_id=row.EmployeeID,
            first_name=row.FirstName,
            last_name=row.LastName,
            email=row.Email,
            department_id=row.DepartmentID,
            manager_id=row.ManagerID,
            hire_date=row.HireDate,
            salary=row.Salary if row.Salary is not None else 0
        )

    def _is_identity_column(self):
        cursor = self.connection.cursor()

        try:
            cursor.execute("""
                SELECT COLUMNPROPERTY(
                    OBJECT_ID('dbo.Employee'),
                    'EmployeeID',
                    'IsIdentity'
                )
            """)

            return cursor.fetchone()[0] == 1

        finally:
            cursor.close()

    def add_employee(self, employee):
        cursor = self.connection.cursor()

        try:
            
            if self._is_identity_column():
                cursor.execute("""
                    INSERT INTO dbo.Employee
                    (
                        FirstName,
                        LastName,
                        Email,
                        DepartmentID,
                        ManagerID,
                        HireDate,
                        Salary
                    )
                    OUTPUT INSERTED.EmployeeID
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                    employee.first_name,
                    employee.last_name,
                    employee.email,
                    employee.department_id,
                    employee.manager_id,
                    employee.hire_date,
                    employee.salary
                )

                employee_id = cursor.fetchone()[0]


            else:
                employee_id = employee.employee_id

                cursor.execute("""
                    INSERT INTO dbo.Employee
                    (
                        EmployeeID,
                        FirstName,
                        LastName,
                        Email,
                        DepartmentID,
                        ManagerID,
                        HireDate,
                        Salary
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                    employee_id,
                    employee.first_name,
                    employee.last_name,
                    employee.email,
                    employee.department_id,
                    employee.manager_id,
                    employee.hire_date,
                    employee.salary
                )

            self._save()
            return employee_id

        finally:
            cursor.close()

    def get_employee_by_id(self, employee_id):
        cursor = self.connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    EmployeeID,
                    FirstName,
                    LastName,
                    Email,
                    DepartmentID,
                    ManagerID,
                    HireDate,
                    Salary
                FROM dbo.Employee
                WHERE EmployeeID = ?
            """, employee_id)

            return self._to_employee(cursor.fetchone())

        finally:
            cursor.close()

    def get_all_employees(self):
        cursor = self.connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    EmployeeID,
                    FirstName,
                    LastName,
                    Email,
                    DepartmentID,
                    ManagerID,
                    HireDate,
                    Salary
                FROM dbo.Employee
                ORDER BY EmployeeID
            """)

            return [
                self._to_employee(row)
                for row in cursor.fetchall()
            ]

        finally:
            cursor.close()

    def update_employee(self, employee):
        cursor = self.connection.cursor()

        try:
            cursor.execute("""
                UPDATE dbo.Employee
                SET
                    FirstName = ?,
                    LastName = ?,
                    Email = ?,
                    DepartmentID = ?,
                    ManagerID = ?,
                    HireDate = ?,
                    Salary = ?
                WHERE EmployeeID = ?
            """,
                employee.first_name,
                employee.last_name,
                employee.email,
                employee.department_id,
                employee.manager_id,
                employee.hire_date,
                employee.salary,
                employee.employee_id
            )

            updated = cursor.rowcount > 0

            self._save()
            return updated

        finally:
            cursor.close()

    def delete_employee(self, employee_id):
        cursor = self.connection.cursor()

        try:
            cursor.execute("""
                DELETE FROM dbo.Employee
                WHERE EmployeeID = ?
            """, employee_id)

            deleted = cursor.rowcount > 0

            self._save()
            return deleted

        finally:
            cursor.close()

    def close_connection(self):
        if self._owns_connection:
            self.connection.close()
