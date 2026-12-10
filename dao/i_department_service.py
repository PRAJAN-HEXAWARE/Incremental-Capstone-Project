
from abc import ABC, abstractmethod


class IDepartmentService(ABC):

    @abstractmethod
    def get_department_by_id(self, department_id):
        pass

    @abstractmethod
    def get_all_departments(self):
        pass

    @abstractmethod
    def add_department(self, department_data):
        pass

    @abstractmethod
    def update_department(self, department_data):
        pass

    @abstractmethod
    def delete_department(self, department_id):
        pass
