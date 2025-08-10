
import random

class Citizen:
    def __init__(self, name, age, job=None):
        self.name = name
        self.age = age
        self.job = job
        self.happiness = 50  # Initial happiness level

    def __str__(self):
        return f"Citizen: {self.name}, Age: {self.age}, Job: {self.job}, Happiness: {self.happiness}"

    def work(self):
        if self.job:
            self.happiness += 10
            print(f"{self.name} is working as a {self.job}.")
        else:
            self.happiness -= 5
            print(f"{self.name} is unemployed and feeling down.")

    def relax(self):
        self.happiness += 15
        print(f"{self.name} is relaxing and enjoying life.")

class Building:
    def __init__(self, name, building_type, capacity):
        self.name = name
        self.building_type = building_type
        self.capacity = capacity
        self.occupants = []

    def __str__(self):
        return f"Building: {self.name}, Type: {self.building_type}, Capacity: {self.capacity}, Occupants: {len(self.occupants)}"

    def add_occupant(self, citizen):
        if len(self.occupants) < self.capacity:
            self.occupants.append(citizen)
            print(f"{citizen.name} moved into {self.name}.")
        else:
            print(f"{self.name} is full. Cannot add {citizen.name}.")

    def remove_occupant(self, citizen):
        if citizen in self.occupants:
            self.occupants.remove(citizen)
            print(f"{citizen.name} moved out of {self.name}.")
        else:
            print(f"{citizen.name} does not live in {self.name}.")

class City:
    def __init__(self, name):
        self.name = name
        self.citizens = []
        self.buildings = []
        self.resources = {"food": 100, "energy": 100}

    def __str__(self):
        return f"City: {self.name}, Population: {len(self.citizens)}, Buildings: {len(self.buildings)}, Resources: {self.resources}"

    def add_citizen(self, citizen):
        self.citizens.append(citizen)
        print(f"{citizen.name} joined the city of {self.name}.")

    def add_building(self, building):
        self.buildings.append(building)
        print(f"{building.name} was built in {self.name}.")

    def simulate_day(self):
        print("\n--- Simulating a day in", self.name, "---")
        for citizen in self.citizens:
            if random.random() < 0.7:  # 70% chance of working
                citizen.work()
                self.resources["food"] -= 1
                self.resources["energy"] -= 2
            else:
                citizen.relax()
                self.resources["food"] -= 2
                self.resources["energy"] -= 1

        # Building maintenance
        for building in self.buildings:
            if building.building_type == "factory":
                self.resources["food"] += 5
            elif building.building_type == "power_plant":
                self.resources["energy"] += 10

        print("Resources:", self.resources)
        if self.resources["food"] < 0 or self.resources["energy"] < 0:
            print("Warning: Resources are running low!")

# Example Usage
city = City("PyCity")

# Create citizens
citizen1 = Citizen("Alice", 30, "Teacher")
citizen2 = Citizen("Bob", 25, "Engineer")
citizen3 = Citizen("Charlie", 40)

# Add citizens to the city
city.add_citizen(citizen1)
city.add_citizen(citizen2)
city.add_citizen(citizen3)

# Create buildings
building1 = Building("School", "education", 10)
building2 = Building("Factory", "factory", 5)
building3 = Building("Power Plant", "power_plant", 3)

# Add buildings to the city
city.add_building(building1)
city.add_building(building2)
city.add_building(building3)

# Add citizens to buildings
building1.add_occupant(citizen1)
building2.add_occupant(citizen2)

# Simulate a few days
for i in range(3):
    city.simulate_day()

print("\n--- City Status ---")
print(city)
for citizen in city.citizens:
    print(citizen)
for building in city.buildings:
    print(building)