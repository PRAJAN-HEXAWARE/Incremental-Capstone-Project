
from util.property_util import PropertyUtil


connection_string = PropertyUtil.get_property_string()

assert "ODBC Driver 17 for SQL Server" in connection_string
assert r".\SQLEXPRESS" in connection_string
assert "WorkHubDB" in connection_string
assert "Trusted_Connection=yes" in connection_string

print("ALL PROPERTY UTIL TESTS PASSED")
