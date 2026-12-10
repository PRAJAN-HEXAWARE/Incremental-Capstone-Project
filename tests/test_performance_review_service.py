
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
    salary=45000
)

manager = Manager(
    employee_id=1,
    first_name="Arun",
    salary=85000
)


print("TEST 1: SUBMIT PERFORMANCE REVIEW")

review1 = PerformanceReview(
    1, employee, manager,
    date(2026, 12, 10), 4,
    "Good performance"
)

assert service.submit(review1)
assert review1.submitted is True

print("Review submitted successfully")


print("\nTEST 2: GET PERFORMANCE REVIEW")

found = service.get_performance_review_by_id(1)

assert found.rating == 4
print("Review Rating:", found.rating)


print("\nTEST 3: DUPLICATE REVIEW CYCLE")

review2 = PerformanceReview(
    2, employee, manager,
    date(2026, 12, 20), 5,
    "Another review"
)

try:
    service.submit(review2)
except DuplicateReviewError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Duplicate review accepted")


print("\nTEST 4: INVALID RATING")

try:
    invalid = PerformanceReview(
        3, employee, manager,
        date(2027, 1, 10), 6,
        "Invalid rating"
    )
    service.submit(invalid)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Invalid rating accepted")


print("\nTEST 5: ADD NEXT YEAR REVIEW")

review3 = PerformanceReview(
    3, employee, manager,
    date(2027, 1, 10), 3,
    "Satisfactory performance"
)

assert service.add_performance_review(review3)
print("Next year review added successfully")


print("\nTEST 6: UPDATE REVIEW")

updated = PerformanceReview(
    3, employee, manager,
    date(2027, 1, 10), 5,
    "Excellent improvement"
)

assert service.update_performance_review(updated)

assert service.get_performance_review_by_id(3).rating == 5

print("Review updated successfully")


print("\nTEST 7: GET ALL REVIEWS")

reviews = service.get_all_performance_reviews()

assert len(reviews) == 2
print("Total Reviews:", len(reviews))


print("\nTEST 8: DELETE DRAFT REVIEW")

deleted = service.delete_performance_review(3)

assert deleted.review_id == 3
print("Draft review deleted successfully")


print("\nTEST 9: DELETE SUBMITTED REVIEW")

try:
    service.delete_performance_review(1)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Submitted review deleted")


print("\nTEST 10: MISSING REVIEWER")

try:
    invalid = PerformanceReview(
        4, employee, None,
        date(2027, 2, 10), 4,
        "No reviewer"
    )
    service.submit(invalid)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Missing reviewer accepted")


print("\nALL PERFORMANCE REVIEW SERVICE TESTS PASSED")
