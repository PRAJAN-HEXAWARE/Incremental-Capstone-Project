
from datetime import date
from entity.employee import Employee


class PerformanceReview:

    def __init__(
        self,
        review_id=0,
        employee=None,
        reviewer=None,
        review_date=None,
        rating=None,
        comments=""
    ):
        self._review_id = review_id
        self._employee = None
        self._reviewer = None
        self._review_date = None
        self._rating = None
        self._comments = ""
        self._submitted = False

        self.employee = employee
        self.reviewer = reviewer
        self.review_date = review_date
        self.rating = rating
        self.comments = comments

    @property
    def review_id(self):
        return self._review_id

    @property
    def employee(self):
        return self._employee

    @employee.setter
    def employee(self, value):
        if value is not None and not isinstance(value, Employee):
            raise ValueError("Employee must be an Employee object")
        self._employee = value

    @property
    def reviewer(self):
        return self._reviewer

    @reviewer.setter
    def reviewer(self, value):
        if value is not None and not isinstance(value, Employee):
            raise ValueError("Reviewer must be an Employee object")
        self._reviewer = value

    @property
    def review_date(self):
        return self._review_date

    @review_date.setter
    def review_date(self, value):
        if value is not None and not isinstance(value, date):
            raise ValueError("Review date must be a date object")
        self._review_date = value

    @property
    def rating(self):
        return self._rating

    @rating.setter
    def rating(self, value):
        if value is not None:
            if type(value) is not int or not 1 <= value <= 5:
                raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    @property
    def comments(self):
        return self._comments

    @comments.setter
    def comments(self, value):
        if not isinstance(value, str):
            raise ValueError("Comments must be text")
        if len(value) > 500:
            raise ValueError("Comments cannot exceed 500 characters")
        self._comments = value

    @property
    def submitted(self):
        return self._submitted

    def submit(self):
        if self._submitted:
            raise ValueError("Review has already been submitted")

        if self.employee is None:
            raise ValueError("Employee is required")

        if self.reviewer is None:
            raise ValueError("Reviewer is required")

        if self.review_date is None:
            raise ValueError("Review date is required")

        if self.rating is None:
            raise ValueError("Rating is required")

        self._submitted = True
        print("Performance review submitted successfully")

    def display_details(self):
        print("Review ID:", self.review_id)
        print(
            "Employee:",
            self.employee.first_name if self.employee else "None"
        )
        print(
            "Reviewer:",
            self.reviewer.first_name if self.reviewer else "None"
        )
        print("Review Date:", self.review_date)
        print("Rating:", self.rating)
        print("Comments:", self.comments)
        print("Submitted:", self.submitted)
