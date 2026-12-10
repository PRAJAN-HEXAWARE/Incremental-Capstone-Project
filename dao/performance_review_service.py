
from dao.i_performance_review_service import (
    IPerformanceReviewService
)
from entity.performance_review import PerformanceReview
from exception.custom_exceptions import DuplicateReviewError


class PerformanceReviewService(IPerformanceReviewService):

    def __init__(self):
        self._reviews = {}

    def _validate(self, review):
        if not isinstance(review, PerformanceReview):
            raise ValueError(
                "Expected a PerformanceReview object"
            )

        if review.review_id <= 0:
            raise ValueError("Review ID must be positive")

        if review.employee is None:
            raise ValueError("Employee is required")

        if review.reviewer is None:
            raise ValueError("Reviewer is required")

        if review.review_date is None:
            raise ValueError("Review date is required")

        if (
            type(review.rating) is not int
            or not 1 <= review.rating <= 5
        ):
            raise ValueError("Rating must be between 1 and 5")

    def _check_duplicate(self, review):
        for existing in self._reviews.values():
            if existing.review_id == review.review_id:
                continue

            if (
                existing.employee.employee_id
                == review.employee.employee_id
                and existing.review_date.year
                == review.review_date.year
            ):
                raise DuplicateReviewError(
                    "Employee already has a review "
                    "for this review cycle"
                )

    def get_performance_review_by_id(
        self, performance_review_id
    ):
        review = self._reviews.get(performance_review_id)

        if review is None:
            raise ValueError("Performance review not found")

        return review

    def get_all_performance_reviews(self):
        return list(self._reviews.values())

    def add_performance_review(
        self, performance_review_data
    ):
        review = performance_review_data

        self._validate(review)

        if review.review_id in self._reviews:
            raise ValueError("Review ID already exists")

        self._check_duplicate(review)

        self._reviews[review.review_id] = review
        return True

    def update_performance_review(
        self, performance_review_data
    ):
        review = performance_review_data

        self._validate(review)

        if review.review_id not in self._reviews:
            raise ValueError("Performance review not found")

        if self._reviews[review.review_id].submitted:
            raise ValueError(
                "Submitted review cannot be updated"
            )

        self._check_duplicate(review)

        self._reviews[review.review_id] = review
        return True

    def delete_performance_review(
        self, performance_review_id
    ):
        review = self.get_performance_review_by_id(
            performance_review_id
        )

        if review.submitted:
            raise ValueError(
                "Submitted review cannot be deleted"
            )

        del self._reviews[performance_review_id]
        return review

    def submit(self, review):
        self._validate(review)

        if review.review_id in self._reviews:
            raise ValueError("Review ID already exists")

        self._check_duplicate(review)

        review.submit()
        self._reviews[review.review_id] = review
        return True
