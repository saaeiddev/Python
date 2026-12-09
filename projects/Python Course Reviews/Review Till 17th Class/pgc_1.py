import random
class Passour():
    def __init__(self):

        self.numbr = 0
        self.List = ["A", "K", "Q", "J", "1", "2", "3", "4", "5", "6", "7", "8", "9", "11", "12", "13", "14"]
        self.one = random.choice(self.List)
        self.two = random.choice(self.List)


    def Game(self, card):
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
        number1 = self.Game(self.one)
        number2 = self.Game(self.two)
        return number1 + number2



c1 = Passour()

print(c1.one)
print(c1.two)

class Game(Passour): # Inheritance
    def __init__(self):
        # self.player1 =
        # self.player2 =
        super().__init__() # Inheritance Func*

    def Plus(self):
        if self.one > self.two:
            return "player1 won"
        else:
            return "player2 won"



























