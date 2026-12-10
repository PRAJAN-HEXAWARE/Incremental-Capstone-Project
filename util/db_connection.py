
import pyodbc

from util.property_util import PropertyUtil


class DBConnection:

    @staticmethod
    def get_connection():
        connection_string = PropertyUtil.get_property_string()

        try:
            connection = pyodbc.connect(
                connection_string,
                timeout=10
            )

            return connection

        except pyodbc.Error as error:
            raise ConnectionError(
                f"Unable to connect to WorkHubDB: {error}"
            ) from error
