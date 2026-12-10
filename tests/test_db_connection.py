
import pyodbc

server = r".\SQLEXPRESS"
database = "WorkHubDB"

connection_string = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

try:
    connection = pyodbc.connect(
        connection_string,
        timeout=10
    )

    cursor = connection.cursor()
    cursor.execute("SELECT DB_NAME()")

    result = cursor.fetchone()

    print("DATABASE CONNECTION SUCCESSFUL")
    print("Connected Database:", result[0])

    cursor.close()
    connection.close()

except pyodbc.Error as error:
    print("DATABASE CONNECTION FAILED")
    print("Error:", error)
