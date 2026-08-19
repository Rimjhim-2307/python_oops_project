class Spacecraft:
    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel

    def travel(self):
        print(self.name, "is travelling")


class CargoShip(Spacecraft):
    def __init__(self, name, fuel, cargo_weight):
        super().__init__(name, fuel)
        self.cargo_weight = cargo_weight

    def travel(self):
        print(self.name, "is carrying", self.cargo_weight, "kg cargo")


class ResearchShip(Spacecraft):
    def __init__(self, name, fuel, research_equipment):
        super().__init__(name, fuel)
        self.research_equipment = research_equipment

    def travel(self):
        print(self.name, "is doing research")


ships = [
    CargoShip("Cargo 1", 100, 500),
    ResearchShip("Research 1", 150, "Telescope")
]

for ship in ships:
    ship.travel()