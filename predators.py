class Predator:
    def __init__(self, name, strength, hunger):
        self.name = name
        self.strength = strength  # affects hunting success
        self.hunger = hunger      # affects how much it needs to eat

    def hunt(self, fish):
        if fish.population <= 0:
            print(f"No {fish.name} to hunt!")
            return 0
        hunted = min(fish.population, self.hunger)
        fish.population -= hunted
        print(f"{self.name} hunted {hunted} {fish.name}. Fish population now {fish.population}")
        return hunted

    def eat(self, amount):
        self.hunger -= amount
        if self.hunger < 0:
            self.hunger = 0
        print(f"{self.name} ate {amount}. Hunger now {self.hunger}")