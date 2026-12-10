
from datetime import date

from dao.performance_review_service import (
    PerformanceReviewService
)
from entity.employee import Employee
from entity.manager import Manager
from entity.performance_review import PerformanceReview
from exception.custom_exceptions import DuplicateReviewError


service = PerformanceReviewService()

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    email="rahul@workhub.com",
    salary=45000
)

manager = Manager(
    employee_id=1,
    first_name="Arun",
    email="arun@workhub.com",
    salary=85000
)


print("TEST 1: SUBMIT VALID REVIEW")

review1 = PerformanceReview(
    review_id=1,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 10),
    rating=4,
    comments="Good performance"
)

assert service.submit(review1)
assert review1.submitted is True

print("Review submitted successfully")


print("\nTEST 2: DUPLICATE REVIEW CYCLE")

review2 = PerformanceReview(
    review_id=2,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 20),
    rating=5,
    comments="Duplicate review"
)

try:
    service.submit(review2)
except DuplicateReviewError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Duplicate review accepted")


print("\nTEST 3: BLOCK SUBMITTED REVIEW UPDATE")

replacement = PerformanceReview(
    review_id=1,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 15),
    rating=5,
    comments="Modified review"
)

try:
    service.update_performance_review(replacement)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Submitted review was replaced")


print("\nTEST 4: BLOCK SUBMITTED REVIEW DELETION")

try:
    service.delete_performance_review(1)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Submitted review was deleted")


print("\nTEST 5: VERIFY ORIGINAL REVIEW")

stored = service.get_performance_review_by_id(1)

assert stored.rating == 4
assert stored.review_date == date(2026, 12, 10)
assert stored.submitted is True

print("Original review preserved")


print("\nTEST 6: ALLOW NEXT YEAR REVIEW")

review3 = PerformanceReview(
    review_id=3,
    employee=employee,
    reviewer=manager,
    review_date=date(2027, 1, 10),
    rating=5,
    comments="Excellent improvement"
)

assert service.add_performance_review(review3)

print("Next year review added successfully")


print("\nTEST 7: INVALID RATING")

try:
    PerformanceReview(
        review_id=4,
        employee=employee,
        reviewer=manager,
        review_date=date(2028, 1, 10),
        rating=6,
        comments="Invalid rating"
    )
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Invalid rating accepted")


print("\nALL REVIEW INTEGRITY TESTS PASSED")
