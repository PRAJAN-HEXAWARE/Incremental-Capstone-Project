
from util.db_connection import DBConnection


print("TEST 1: DATABASE CONNECTION")

connection = DBConnection.get_connection()

assert connection is not None
print("Database connection established successfully")


print("\nTEST 2: VERIFY DATABASE NAME")

cursor = connection.cursor()

cursor.execute("SELECT DB_NAME()")
database_name = cursor.fetchone()[0]

assert database_name == "WorkHubDB"

print("Connected database:", database_name)


print("\nTEST 3: VERIFY REQUIRED TABLES")

cursor.execute("""
    SELECT TABLE_NAME
    FROM INFORMATION_SCHEMA.TABLES
    WHERE TABLE_TYPE = 'BASE TABLE'
""")

existing_tables = {
    row[0].lower()
    for row in cursor.fetchall()
}

required_tables = {
    "plant",
    "department",
    "employee",
    "leaverequest",
    "timesheet",
    "performancereview"
}

missing_tables = required_tables - existing_tables

assert not missing_tables, (
    f"Missing required tables: {missing_tables}"
)

print("All six required tables found")


print("\nTEST 4: VERIFY DATABASE RECORD COUNTS")

for table in [
    "Plant",
    "Department",
    "Employee",
    "LeaveRequest",
    "Timesheet",
    "PerformanceReview"
]:
    cursor.execute(f"SELECT COUNT(*) FROM dbo.[{table}]")
    count = cursor.fetchone()[0]

    print(f"{table}: {count} records")


cursor.close()
connection.close()

print("\nALL DATABASE CONNECTION TESTS PASSED")
