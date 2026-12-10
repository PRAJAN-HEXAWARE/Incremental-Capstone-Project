
from dao.i_plant_service import IPlantService
from entity.plant import Plant


class PlantService(IPlantService):

    def __init__(self):
        self._plants = {}

    def _validate(self, plant):
        if not isinstance(plant, Plant):
            raise ValueError("Expected a Plant object")

        if plant.plant_id <= 0:
            raise ValueError("Plant ID must be positive")

        if not plant.plant_name.strip():
            raise ValueError("Plant name cannot be empty")

        if not plant.city.strip():
            raise ValueError("City cannot be empty")

    def get_plant_by_id(self, plant_id):
        plant = self._plants.get(plant_id)

        if plant is None:
            raise ValueError(f"Plant {plant_id} not found")

        return plant

    def get_all_plants(self):
        return list(self._plants.values())

    def add_plant(self, plant_data):
        self._validate(plant_data)

        if plant_data.plant_id in self._plants:
            raise ValueError("Plant ID already exists")

        self._plants[plant_data.plant_id] = plant_data
        return True

    def update_plant(self, plant_data):
        self._validate(plant_data)

        if plant_data.plant_id not in self._plants:
            raise ValueError("Plant not found")

        self._plants[plant_data.plant_id] = plant_data
        return True

    def delete_plant(self, plant_id):
        plant = self.get_plant_by_id(plant_id)
        del self._plants[plant_id]
        return plant
