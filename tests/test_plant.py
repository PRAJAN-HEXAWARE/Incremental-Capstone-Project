
from entity.plant import Plant


print("TEST 1: CREATE PLANT")

plant = Plant(
    plant_id=1,
    plant_name="Chennai Manufacturing Plant",
    city="Chennai"
)

plant.display_details()


print("\nTEST 2: UPDATE PLANT NAME")

plant.plant_name = "Chennai Industrial Plant"
print("Updated Plant Name:", plant.plant_name)


print("\nTEST 3: UPDATE CITY")

plant.city = "Coimbatore"
print("Updated City:", plant.city)


print("\nTEST 4: INVALID PLANT NAME")

try:
    plant.plant_name = 12345
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 5: INVALID CITY")

try:
    plant.city = 100
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 6: PLANT NAME LENGTH")

try:
    plant.plant_name = "A" * 101
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 7: CITY LENGTH")

try:
    plant.city = "B" * 51
except ValueError as error:
    print("Validation successful:", error)


print("\nTEST 8: DEFAULT CONSTRUCTOR")

default_plant = Plant()

print("Default Plant ID:", default_plant.plant_id)
print("Default Plant Name:", repr(default_plant.plant_name))
print("Default City:", repr(default_plant.city))


print("\nALL PLANT TESTS COMPLETED")
