
from abc import ABC, abstractmethod


class IPerformanceReviewService(ABC):

    @abstractmethod
    def get_performance_review_by_id(self, performance_review_id):
        pass

    @abstractmethod
    def get_all_performance_reviews(self):
        pass

    @abstractmethod
    def add_performance_review(self, performance_review_data):
        pass

    @abstractmethod
    def update_performance_review(self, performance_review_data):
        pass

    @abstractmethod
    def delete_performance_review(self, performance_review_id):
        pass
