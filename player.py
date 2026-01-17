class Player:
    def __init__(self, name, chips=3):
        self.name = name
        self.chips = chips

    def gain_chips(self, amount):
        self.chips += amount

    def lose_chips(self, amount):
        self.chips -= amount