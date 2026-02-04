from islands import Island
from fish import Fish
from predators import Predator
from submarines import Submarine

# Create universe objects
island1 = Island("Coral Cove", 500, 1000)
island2 = Island("Shark Bay", 800, 2000)

clownfish = Fish("Clownfish", 200, 5)
tuna = Fish("Tuna", 150, 8)

shark = Predator("Shark", 50, 30)
orca = Predator("Orca", 70, 40)

sub = Submarine("Nautilus", 100, island1)

# Simulate interactions
island1.grow_resources(200)
clownfish.swim()
clownfish.reproduce()
shark.hunt(clownfish)
shark.eat(20)
sub.travel_to(island2)
sub.gather_resources(500)
sub.refuel(50)