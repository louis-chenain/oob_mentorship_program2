class Submarine:
    def __init__(self, name, fuel, location):
        self.name = name
        self.fuel = fuel          # fuel limits travel
        self.location = location  # current island

    def travel_to(self, island):
        if self.fuel <= 0:
            print(f"{self.name} cannot travel, no fuel")
            return
        fuel_cost = 10 + island.size // 100  # bigger islands cost more fuel
        if self.fuel < fuel_cost:
            print(f"{self.name} does not have enough fuel to reach {island.name}")
            return
        self.fuel -= fuel_cost
        self.location = island
        print(f"{self.name} traveled to {island.name}. Fuel left: {self.fuel}")

    def gather_resources(self, amount):
        gathered = self.location.be_harvested(amount)
        print(f"{self.name} gathered {gathered} resources from {self.location.name}")
        return gathered

    def refuel(self, amount):
        self.fuel += amount
        print(f"{self.name} refueled {amount}. Total fuel: {self.fuel}")