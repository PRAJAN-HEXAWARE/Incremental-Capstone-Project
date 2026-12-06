
class Plant:

    def __init__(
        self,
        plant_id=0,
        plant_name="",
        city=""
    ):
        self._plant_id = plant_id
        self._plant_name = ""
        self._city = ""

        self.plant_name = plant_name
        self.city = city

    @property
    def plant_id(self):
        return self._plant_id

    @property
    def plant_name(self):
        return self._plant_name

    @plant_name.setter
    def plant_name(self, value):
        if not isinstance(value, str):
            raise ValueError("Plant name must be text")

        if len(value) > 100:
            raise ValueError(
                "Plant name cannot exceed 100 characters"
            )

        self._plant_name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        if not isinstance(value, str):
            raise ValueError("City must be text")

        if len(value) > 50:
            raise ValueError(
                "City cannot exceed 50 characters"
            )

        self._city = value

    def display_details(self):
        print("Plant ID:", self.plant_id)
        print("Plant Name:", self.plant_name)
        print("City:", self.city)
