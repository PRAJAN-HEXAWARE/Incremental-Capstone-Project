
from dao.plant_service import PlantService
from entity.plant import Plant


service = PlantService()

print("TEST 1: ADD PLANTS")

plant1 = Plant(1, "Chennai Plant", "Chennai")
plant2 = Plant(2, "Salem Plant", "Salem")

assert service.add_plant(plant1)
assert service.add_plant(plant2)
assert len(service.get_all_plants()) == 2
print("Plants added successfully")


print("\nTEST 2: GET PLANT")

found = service.get_plant_by_id(1)
assert found.plant_name == "Chennai Plant"
print("Plant Found:", found.plant_name)


print("\nTEST 3: UPDATE PLANT")

updated = Plant(1, "Chennai Industrial Plant", "Chennai")
assert service.update_plant(updated)
assert service.get_plant_by_id(1).plant_name == updated.plant_name
print("Plant updated successfully")


print("\nTEST 4: DUPLICATE PLANT")

try:
    service.add_plant(plant2)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Duplicate plant accepted")


print("\nTEST 5: INVALID PLANT NAME")

try:
    service.add_plant(Plant(3, "", "Mumbai"))
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Empty plant name accepted")


print("\nTEST 6: INVALID CITY")

try:
    service.add_plant(Plant(4, "Test Plant", ""))
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Empty city accepted")


print("\nTEST 7: PLANT NOT FOUND")

try:
    service.get_plant_by_id(999)
except ValueError as error:
    print("Validation successful:", error)
else:
    raise AssertionError("Missing plant accepted")


print("\nTEST 8: DELETE PLANT")

deleted = service.delete_plant(2)

assert deleted.plant_id == 2
assert len(service.get_all_plants()) == 1

print("Plant deleted successfully")


print("\nALL PLANT SERVICE TESTS PASSED")
