class Player:
    category = "Batsman"      # class variable

    # constructor function
    def __init__(self, name, jerseyNo):
        self.name = name
        self.jerseyNo = jerseyNo

    # __str__ function
    def __str__(self):
        return f"{self.name} is a {self.category} and his jersey no is {self.jerseyNo}"

pl1 = Player("Virat", 18)

print(pl1)
