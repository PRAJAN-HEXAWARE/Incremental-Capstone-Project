
from abc import ABC, abstractmethod


class IPlantService(ABC):

    @abstractmethod
    def get_plant_by_id(self, plant_id):
        pass

    @abstractmethod
    def get_all_plants(self):
        pass

    @abstractmethod
    def add_plant(self, plant_data):
        pass

    @abstractmethod
    def update_plant(self, plant_data):
        pass

    @abstractmethod
    def delete_plant(self, plant_id):
        pass
