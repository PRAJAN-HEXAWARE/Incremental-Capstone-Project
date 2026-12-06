
from entity.employee import Employee
from entity.manager import Manager

manager = Manager(
    employee_id=1,
    first_name="Arun",
    last_name="Kumar",
    email="arun@workhub.com",
    department_id=10,
    salary=80000
)

employee = Employee(
    employee_id=2,
    first_name="Rahul",
    last_name="Sharma",
    email="rahul@workhub.com",
    department_id=10,
    salary=45000
)

manager.add_direct_report(employee)

print("INHERITANCE TEST")
print("Manager is Employee:", isinstance(manager, Employee))

print("\nDIRECT REPORT TEST")
print("Employee Manager ID:", employee.manager_id)
print("Total Direct Reports:", len(manager.get_direct_reports()))

print("\nPOLYMORPHISM TEST")

people = [employee, manager]

for person in people:
    print("--------------------")
    person.display_details()

print("\nSELF-MANAGEMENT VALIDATION")

try:
    manager.add_direct_report(manager)
except ValueError as error:
    print("Validation successful:", error)
