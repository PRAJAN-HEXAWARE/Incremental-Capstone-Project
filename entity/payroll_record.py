
from decimal import Decimal, InvalidOperation
from entity.employee import Employee


class PayrollRecord:

    def __init__(
        self,
        payroll_id=0,
        employee=None,
        gross_pay=0,
        deductions=0
    ):
        self._payroll_id = payroll_id
        self._employee = None
        self._gross_pay = Decimal("0")
        self._deductions = Decimal("0")
        self._net_pay = Decimal("0")

        self.employee = employee
        self.gross_pay = gross_pay
        self.deductions = deductions

    @property
    def payroll_id(self):
        return self._payroll_id

    @property
    def employee(self):
        return self._employee

    @employee.setter
    def employee(self, value):
        if value is not None and not isinstance(value, Employee):
            raise ValueError("Employee must be an Employee object")
        self._employee = value

    @property
    def gross_pay(self):
        return self._gross_pay

    @gross_pay.setter
    def gross_pay(self, value):
        amount = self._to_amount(value)

        if amount < 0:
            raise ValueError("Gross pay cannot be negative")

        if self._deductions > amount:
            raise ValueError("Deductions cannot exceed gross pay")

        self._gross_pay = amount
        self.calculate_net_pay()

    @property
    def deductions(self):
        return self._deductions

    @deductions.setter
    def deductions(self, value):
        amount = self._to_amount(value)

        if amount < 0:
            raise ValueError("Deductions cannot be negative")

        if amount > self._gross_pay:
            raise ValueError("Deductions cannot exceed gross pay")

        self._deductions = amount
        self.calculate_net_pay()

    @property
    def net_pay(self):
        return self._net_pay

    @staticmethod
    def _to_amount(value):
        if isinstance(value, bool):
            raise ValueError("Pay amount must be numeric")

        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError("Pay amount must be numeric")

        if not amount.is_finite():
            raise ValueError("Pay amount must be finite")

        if amount.as_tuple().exponent < -2:
            raise ValueError("Pay amount supports two decimal places")

        return amount.quantize(Decimal("0.01"))

    def calculate_net_pay(self):
        self._net_pay = self._gross_pay - self._deductions
        return self._net_pay

    def display_details(self):
        print("Payroll ID:", self.payroll_id)
        print(
            "Employee:",
            self.employee.first_name if self.employee else "None"
        )
        print("Gross Pay:", self.gross_pay)
        print("Deductions:", self.deductions)
        print("Net Pay:", self.net_pay)
