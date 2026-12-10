
from util.db_connection import DBConnection


connection = DBConnection.get_connection()

try:
    cursor = connection.cursor()

    print("EMPLOYEE TABLE STRUCTURE")
    print("-" * 65)

    cursor.execute("""
        SELECT
            COLUMN_NAME,
            DATA_TYPE,
            IS_NULLABLE,
            COLUMN_DEFAULT
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = 'dbo'
          AND TABLE_NAME = 'Employee'
        ORDER BY ORDINAL_POSITION
    """)

    columns = cursor.fetchall()

    if not columns:
        raise RuntimeError("Employee table not found")

    for column in columns:
        print(
            f"Column: {column[0]}, "
            f"Type: {column[1]}, "
            f"Nullable: {column[2]}, "
            f"Default: {column[3]}"
        )

    print("\nPRIMARY KEY")

    cursor.execute("""
        SELECT COLUMN_NAME
        FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
        WHERE TABLE_SCHEMA = 'dbo'
          AND TABLE_NAME = 'Employee'
          AND CONSTRAINT_NAME IN (
              SELECT CONSTRAINT_NAME
              FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS
              WHERE TABLE_SCHEMA = 'dbo'
                AND TABLE_NAME = 'Employee'
                AND CONSTRAINT_TYPE = 'PRIMARY KEY'
          )
    """)

    for row in cursor.fetchall():
        print(row[0])

    print("\nFOREIGN KEYS")

    cursor.execute("""
        SELECT
            COL_NAME(fkc.parent_object_id, fkc.parent_column_id),
            OBJECT_NAME(fkc.referenced_object_id),
            COL_NAME(fkc.referenced_object_id, fkc.referenced_column_id)
        FROM sys.foreign_key_columns AS fkc
        WHERE fkc.parent_object_id = OBJECT_ID('dbo.Employee')
    """)

    for row in cursor.fetchall():
        print(f"{row[0]} -> {row[1]}.{row[2]}")

    print("\nEMPLOYEE RECORD COUNT")

    cursor.execute("SELECT COUNT(*) FROM dbo.Employee")
    print("Total employees:", cursor.fetchone()[0])

    cursor.close()

finally:
    connection.close()

print("\nEMPLOYEE SCHEMA INSPECTION COMPLETED")
