class Bank_Account():

    def __init__(self, name, last_name, balance):
        self.name = name
        self.last_name = last_name
        self.balance = balance

        
    def Deposit(self, number):
        if number > 0:
            self.balance += number

    def Withdrawal(self, number):
        if self.balance >= number + 10 and number > 0:
            self.balance -= number

    def Money_transfer(self, Bank_Account,  number):
        self.Withdrawal(number)
        Bank_Account.Deposit(number)


bank1 = Bank_Account("saeid", "dehghan", 10)
bank2 = Bank_Account("ali", "mohseni", 0)
bank3 = Bank_Account("reza", "k", 5)
bank1.Deposit(1000000)
bank2.Deposit(23534653242)
bank3.Deposit(344656575423134)

print(f"bank1.name : {bank1.name} --- bank1.last_name : {bank1.last_name} --- bank1.balance : {bank1.balance}")
print(f"bank2.name : {bank2.name} --- bank2.last_name : {bank2.last_name} --- bank2.balance : {bank2.balance}")
print(f"bank3.name : {bank3.name} --- bank3.last_name : {bank3.last_name} --- bank3.balance : {bank3.balance}")
