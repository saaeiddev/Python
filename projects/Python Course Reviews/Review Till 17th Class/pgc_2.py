import random

class Pcards():
    def __init__(self):

        self.number = 0
        self.List_g = ["A", "K", "Q", "J", "1", "2", "3", "4", "5", "6", "7", "8", "9", "11", "12", "13", "14"]
        self.one = random.choice(self.List_g)
        self.two = random.choice(self.List_g)

    def Pgame(self, card):
        if card == "A":
            return 14
        elif card == "K":
            return 13
        elif card == "Q":
            return 12
        elif card == "J":
            return 11
        else:
            return int(card)

    def sum(self):
        N_1 = self.Pgame(self.one)
        N_2 = self.Pgame(self.two)
        return N_1 + N_2

gc_1 = Pcards()

print(gc_1.one)
print(gc_1.two)

class Game(Pcards): # Inheritance

    def __init__(self):

        super().__init__() # Inheritance Func*

    def Plus(self):

        if self.one > self.two:

            return "player one won"
        else:
            return "player two won"

