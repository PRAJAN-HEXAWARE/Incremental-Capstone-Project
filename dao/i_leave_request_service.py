
from abc import ABC, abstractmethod


class ILeaveRequestService(ABC):

    @abstractmethod
    def get_leave_request_by_id(self, leave_request_id):
        pass

    @abstractmethod
    def get_all_leave_requests(self):
        pass

    @abstractmethod
    def add_leave_request(self, leave_request_data):
        pass

    @abstractmethod
    def update_leave_request(self, leave_request_data):
        pass

    @abstractmethod
    def delete_leave_request(self, leave_request_id):
        pass
