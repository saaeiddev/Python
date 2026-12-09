class Bank():
    def __init__(self, name, lastname, ncode, balance):
        self.name = name
        self.lastname = lastname
        self.ncode = ncode
        self.balance = balance

    def Deposit(self, number):
        if number>0:
            self.balance += number

    def Withdrawal(self, number):
        if self.balance >= number:
            self.balance -= number

b1 = Bank("alireza", "zx", 2345767990, 100000)
print(f" b1. name : {b1.name} --- lastname : {b1.lastname} --- ncode : {b1.ncode} --- balance : {b1.balance}")
b1.Deposit(999)
print(b1.balance)
b1.Withdrawal(400)
print(b1.balance)


