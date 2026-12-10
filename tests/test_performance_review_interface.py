
from datetime import date

from dao.i_performance_review_service import IPerformanceReviewService
from entity.employee import Employee
from entity.manager import Manager
from entity.performance_review import PerformanceReview


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    IPerformanceReviewService()
    raise AssertionError("Abstract class was instantiated")
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: CONCRETE IMPLEMENTATION")


class MockPerformanceReviewService(IPerformanceReviewService):

    def __init__(self):
        self.reviews = {}

    def get_performance_review_by_id(self, performance_review_id):
        return self.reviews.get(performance_review_id)

    def get_all_performance_reviews(self):
        return list(self.reviews.values())

    def add_performance_review(self, performance_review_data):
        self.reviews[
            performance_review_data.review_id
        ] = performance_review_data
        return True

    def update_performance_review(self, performance_review_data):
        self.reviews[
            performance_review_data.review_id
        ] = performance_review_data
        return True

    def delete_performance_review(self, performance_review_id):
        return self.reviews.pop(performance_review_id, None)


service = MockPerformanceReviewService()

assert isinstance(service, IPerformanceReviewService)
print("Implements IPerformanceReviewService: True")


print("\nTEST 3: ADD PERFORMANCE REVIEW")

employee = Employee(
    employee_id=101,
    first_name="Rahul",
    last_name="Kumar",
    salary=45000
)

manager = Manager(
    employee_id=102,
    first_name="Arun",
    last_name="Sharma",
    salary=85000
)

review = PerformanceReview(
    review_id=1,
    employee=employee,
    reviewer=manager,
    review_date=date(2026, 12, 10),
    rating=4,
    comments="Good performance"
)

assert service.add_performance_review(review) is True
assert service.get_performance_review_by_id(1) is review

print("Performance review added successfully")


print("\nTEST 4: GET ALL PERFORMANCE REVIEWS")

reviews = service.get_all_performance_reviews()

assert len(reviews) == 1
print("Total Performance Reviews:", len(reviews))


print("\nTEST 5: UPDATE PERFORMANCE REVIEW")

review.rating = 5
review.comments = "Excellent performance"

assert service.update_performance_review(review) is True
assert service.get_performance_review_by_id(1).rating == 5

print("Performance review updated successfully")
print("Updated Rating:", review.rating)


print("\nTEST 6: DELETE PERFORMANCE REVIEW")

deleted = service.delete_performance_review(1)

assert deleted is review
assert service.get_performance_review_by_id(1) is None

print("Performance review deleted successfully")


print("\nALL PERFORMANCE REVIEW INTERFACE TESTS PASSED")
