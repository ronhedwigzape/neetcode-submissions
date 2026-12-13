class Pet:
    def __init__(self, name: str, species: str, hunger: int, energy: int):
        self.name = name
        self.species = species
        self.hunger = hunger
        self.energy = energy

whiskers1 = Pet("Whiskers", "cat", 6, 8)
whiskers2 = Pet("Whiskers", "cat", 3, 10)

print(f"Initial Attributes: Whiskers ({whiskers1.species}) - Hunger: {whiskers1.hunger}, Energy: {whiskers1.energy}")
print(f"Modified Attributes: Whiskers ({whiskers2.species}) - Hunger: {whiskers2.hunger}, Energy: {whiskers2.energy}")

# TODO: Print Whiskers' initial attributes


# TODO: Modify Whiskers' attributes:
#  - Decrease hunger by 3
#  - Increase energy by 2

# TODO: Print Whiskers' modified attributes
