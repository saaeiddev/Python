class Bank():
    def __init__(self, name, lastname, code, balance):
        self.name = name
        self.lastname = lastname
        self.code = code
        self.balance = balance

    def Deposit(self, number):
        if number > 0:
            self.balance += number
        else:
            pass

    def Wid(self, number):
        if number <= self.balance:
            self.balance -= number


b1 = Bank("saeid", "dehghan", 6166, 660)
print(b1)
print(b1.balance)
d = b1.Deposit(600)
print(b1.balance)
w = b1.Wid(10)
print(b1.balance)
print(f" b1.name : {b1.name} --- lastname : {b1.lastname} --- code : {b1.code} --- balance : {b1.balance}")
ww = b1.Wid(15)
print(b1.balance)



