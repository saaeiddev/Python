class Bank():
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

    def Money_transfer(self, bank, number):
        self.Withdrawal(number)
        bank.Deposit(number)

bank1 = Bank("saeid", "dehghan", 1000000)
bank2 = Bank("ali", "khodaei", 0)
bank2.Deposit(60000)
bank3 = Bank("hassan", "hassani", 1000000)
bank3.Deposit(300000000)
print(f"bank1.name : {bank1.name}--- bank1.last_name : {bank1.last_name}--- bank1.balance : {bank1.balance}")
print(f"bank3 : {bank3.balance} --- bank2 : {bank2.balance}")




