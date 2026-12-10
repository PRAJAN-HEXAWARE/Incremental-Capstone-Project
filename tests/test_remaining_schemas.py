
from util.db_connection import DBConnection

tables = [
    "Department",
    "Plant",
    "LeaveRequest",
    "Timesheet",
    "PerformanceReview"
]

connection = DBConnection.get_connection()

try:
    cursor = connection.cursor()

    for table in tables:
        print("\n" + "=" * 65)
        print(f"TABLE: {table}")
        print("=" * 65)

        cursor.execute("""
            SELECT
                COLUMN_NAME,
                DATA_TYPE,
                IS_NULLABLE,
                COLUMN_DEFAULT
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = 'dbo'
              AND TABLE_NAME = ?
            ORDER BY ORDINAL_POSITION
        """, table)

        for row in cursor.fetchall():
            print(
                f"{row[0]} | {row[1]} | "
                f"Nullable={row[2]} | Default={row[3]}"
            )

        print("\nPRIMARY KEY / IDENTITY")

        cursor.execute("""
            SELECT
                c.name,
                COLUMNPROPERTY(
                    c.object_id,
                    c.name,
                    'IsIdentity'
                )
            FROM sys.columns c
            JOIN sys.index_columns ic
              ON ic.object_id = c.object_id
             AND ic.column_id = c.column_id
            JOIN sys.indexes i
              ON i.object_id = ic.object_id
             AND i.index_id = ic.index_id
            WHERE c.object_id = OBJECT_ID(?)
              AND i.is_primary_key = 1
        """, f"dbo.{table}")

        for row in cursor.fetchall():
            print(f"{row[0]} | Identity={row[1]}")

        print("\nFOREIGN KEYS")

        cursor.execute("""
            SELECT
                COL_NAME(
                    parent_object_id,
                    parent_column_id
                ),
                OBJECT_NAME(referenced_object_id),
                COL_NAME(
                    referenced_object_id,
                    referenced_column_id
                )
            FROM sys.foreign_key_columns
            WHERE parent_object_id = OBJECT_ID(?)
        """, f"dbo.{table}")

        for row in cursor.fetchall():
            print(f"{row[0]} -> {row[1]}.{row[2]}")

        cursor.execute(
            f"SELECT COUNT(*) FROM dbo.[{table}]"
        )

        print("\nRECORD COUNT:", cursor.fetchone()[0])

    cursor.close()

finally:
    connection.close()

print("\nALL REMAINING TABLE SCHEMAS INSPECTED")
