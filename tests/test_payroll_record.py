
from decimal import Decimal

from entity.employee import Employee
from entity.payroll_record import PayrollRecord


employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    salary=50000
)

print("TEST 1: CREATE PAYROLL RECORD")

payroll = PayrollRecord(
    payroll_id=1,
    employee=employee,
    gross_pay=50000,
    deductions=5000
)

payroll.display_details()

print("\nTEST 2: CALCULATE NET PAY")
print("Calculated Net Pay:", payroll.calculate_net_pay())

assert payroll.net_pay == Decimal("45000.00")

print("\nTEST 3: UPDATE DEDUCTIONS")

payroll.deductions = 7000
print("Updated Net Pay:", payroll.net_pay)

assert payroll.net_pay == Decimal("43000.00")

print("\nTEST 4: NEGATIVE GROSS PAY")

try:
    payroll.gross_pay = -1000
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 5: NEGATIVE DEDUCTIONS")

try:
    payroll.deductions = -500
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 6: DEDUCTIONS GREATER THAN GROSS PAY")

try:
    payroll.deductions = 60000
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 7: DECIMAL PRECISION")

payroll.gross_pay = Decimal("55000.75")
payroll.deductions = Decimal("5500.25")

print("Net Pay:", payroll.net_pay)

assert payroll.net_pay == Decimal("49500.50")

print("\nTEST 8: DEFAULT CONSTRUCTOR")

default_payroll = PayrollRecord()

print("Default Payroll ID:", default_payroll.payroll_id)
print("Default Net Pay:", default_payroll.net_pay)

print("\nTEST 9: INVALID AMOUNT")

try:
    payroll.gross_pay = "invalid"
except ValueError as error:
    print("Validation successful:", error)

print("\nALL PAYROLL TESTS COMPLETED")
