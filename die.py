import random

class Die:
    def __init__(self, sides=[]):
        self.sides = sides

    def roll(self):
        input("Press Enter to roll: ")
        roll = random.choice(self.sides)
        print(f"You rolled: {roll}")
        return roll
    
lrc_die = Die(sides=['Left', 'Right', 'Center', 'Dot', 'Dot', 'Dot'])