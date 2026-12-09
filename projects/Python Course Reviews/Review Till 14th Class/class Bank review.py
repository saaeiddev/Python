class Bank_Account():
    def __init__(self, name, lastname, serial_number):
        self.name = name
        self.lastname = lastname
        self.serial_number = serial_number
        self.balance = 100


    def Deposit(self, number):
        if number > 0:
            self.balance += number

    def Bardasht(self, number):
        if number <= self.balance:
            self.balance -= number

    def Money_Transfer(self, number):


bank1 = Bank_Account("iman", "ghodrati", 1000000000)
print(bank1)
print(f" bank1. name : {bank1.name}   lastname : {bank1.lastname}   serial_number : {bank1.serial_number}")
bank1.Deposit(369)
bank1.Bardasht(10)
print(bank1.Deposit)
print(bank1.Bardasht)

