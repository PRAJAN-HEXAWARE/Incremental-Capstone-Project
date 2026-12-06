
from datetime import date
from entity.employee import Employee
from entity.manager import Manager
from entity.performance_review import PerformanceReview


employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    email="rahul@workhub.com",
    salary=45000
)

manager = Manager(
    employee_id=102,
    first_name="Arun",
    last_name="Sharma",
    email="arun@workhub.com",
    salary=85000
)

print("TEST 1: CREATE PERFORMANCE REVIEW")

review = PerformanceReview(
    review_id=1,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 6),
    rating=4,
    comments="Good performance and teamwork"
)

review.display_details()

print("\nTEST 2: SUBMIT PERFORMANCE REVIEW")
review.submit()
print("Submitted Status:", review.submitted)

print("\nTEST 3: DUPLICATE SUBMISSION")

try:
    review.submit()
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 4: INVALID RATING ABOVE 5")

try:
    review.rating = 6
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 5: INVALID RATING BELOW 1")

try:
    review.rating = 0
except ValueError as error:
    print("Validation successful:", error)

print("\nTEST 6: VALID RATING UPDATE")

review2 = PerformanceReview(
    review_id=2,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 7),
    rating=3,
    comments="Satisfactory performance"
)

review2.rating = 5
print("Updated Rating:", review2.rating)

print("\nTEST 7: DEFAULT CONSTRUCTOR")

default_review = PerformanceReview()
print("Default Review ID:", default_review.review_id)
print("Default Submitted Status:", default_review.submitted)

print("\nTEST 8: MISSING REVIEWER")

try:
    incomplete_review = PerformanceReview(
        review_id=3,
        employee=employee,
        review_date=date(2026, 12, 8),
        rating=4
    )
    incomplete_review.submit()
except ValueError as error:
    print("Validation successful:", error)
