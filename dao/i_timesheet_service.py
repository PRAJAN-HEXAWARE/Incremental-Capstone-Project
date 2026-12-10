
from abc import ABC, abstractmethod


class ITimesheetService(ABC):

    @abstractmethod
    def get_timesheet_by_id(self, timesheet_id):
        pass

    @abstractmethod
    def get_all_timesheets(self):
        pass

    @abstractmethod
    def add_timesheet(self, timesheet_data):
        pass

    @abstractmethod
    def update_timesheet(self, timesheet_data):
        pass

    @abstractmethod
    def delete_timesheet(self, timesheet_id):
        pass
