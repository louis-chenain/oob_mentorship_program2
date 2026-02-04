class Island:
    def __init__(self, name, size, resources):
        self.name = name
        self.size = size              # size affects max resource capacity
        self.resources = resources    # available resources on the island

    def grow_resources(self, amount):
        self.resources += amount
        print(f"{self.name} generated {amount} resources. Total: {self.resources}")

    def be_harvested(self, amount):
        harvested = min(amount, self.resources)
        self.resources -= harvested
        print(f"{harvested} resources harvested from {self.name}. Remaining: {self.resources}")
        return harvested