class Fish:
    def __init__(self, name, population, speed):
        self.name = name
        self.population = population  # current population near islands
        self.speed = speed            # speed affects survival and movement

    def swim(self):
        print(f"{self.name} swims at speed {self.speed}")

    def reproduce(self):
        new_fish = max(1, self.population // 10)  # reproduction depends on current population
        self.population += new_fish
        print(f"{self.name} reproduced {new_fish} new fish. Total population: {self.population}")