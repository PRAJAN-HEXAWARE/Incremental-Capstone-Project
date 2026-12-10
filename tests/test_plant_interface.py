
from dao.i_plant_service import IPlantService
from entity.plant import Plant


print("TEST 1: ABSTRACT CLASS VALIDATION")

try:
    IPlantService()
    raise AssertionError("Abstract class was instantiated")
except TypeError as error:
    print("Validation successful:", error)


print("\nTEST 2: CONCRETE IMPLEMENTATION")


class MockPlantService(IPlantService):

    def __init__(self):
        self.plants = {}

    def get_plant_by_id(self, plant_id):
        return self.plants.get(plant_id)

    def get_all_plants(self):
        return list(self.plants.values())

    def add_plant(self, plant_data):
        self.plants[plant_data.plant_id] = plant_data
        return True

    def update_plant(self, plant_data):
        self.plants[plant_data.plant_id] = plant_data
        return True

    def delete_plant(self, plant_id):
        return self.plants.pop(plant_id, None)


service = MockPlantService()

print(
    "Implements IPlantService:",
    isinstance(service, IPlantService)
)

assert isinstance(service, IPlantService)


print("\nTEST 3: ADD PLANT")

plant = Plant(
    plant_id=1,
    plant_name="Chennai Manufacturing Plant",
    city="Chennai"
)

service.add_plant(plant)

assert service.get_plant_by_id(1) is plant
print("Plant added successfully")


print("\nTEST 4: GET ALL PLANTS")

plants = service.get_all_plants()

assert len(plants) == 1
print("Total Plants:", len(plants))


print("\nTEST 5: UPDATE PLANT")

plant.plant_name = "Chennai Industrial Plant"

service.update_plant(plant)

assert service.get_plant_by_id(1).plant_name == "Chennai Industrial Plant"
print("Plant updated successfully")


print("\nTEST 6: DELETE PLANT")

service.delete_plant(1)

assert service.get_plant_by_id(1) is None
print("Plant deleted successfully")


print("\nALL PLANT INTERFACE TESTS PASSED")
