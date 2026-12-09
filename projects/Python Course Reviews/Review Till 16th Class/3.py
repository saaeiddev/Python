class Bank():
    def __init__(self, name, lastname, ncode, balance): # Attributes
        self.name = name
        self.lastname = lastname
        self.ncode = ncode
        self.balance = balance

    def Deposit(self, number): # this is a Method
        if number > 0:
            self.balance+= number

    def Withdrawal(self, number): # this is a Method 
        if number >= self.balance:
            self.balance -= number

   # def Money_Transfer(self, number):


b1 = Bank("iman", "khodaei", 69999333, 10000)
print(b1)
print(f" b1. name : {b1.name} --- lastname : {b1.lastname} --- ncode : {b1.ncode} --- balance : {b1.balance}")


print(b1.name)
print(b1.lastname)
print(b1.ncode)
print(b1.balance)

print(b1.Deposit(900))
print(b1.Withdrawal(30))
print(b1.balance)


