import self as self


class Bank_Account():
    def __init__(self, pname, plast_name, pjob, pbalance):
    self.pname = pname
    self.your_last_name = your_last_name
    self.your_job = your_job
    self.your_balance = your_balance

    def Deposit(self, number):
        if number > 0:
            self.your_balance += number

    def Withdrawal(self, number):
        if self.your_balance >= number + 15 and number > 0:
            self.your_balance -= number

    def Money_Transfer(self, Bank_Account, your_name):
        self.Withdrawal(number)
        Bank_Account.Deposit(number)


bank_acc1 = Bank_Account("saeid", "dehghan", "programmer_and_designer", 1000000)
bank_acc2 = Bank_Account("ali", "mohseni", "programmer", 1000)
bank_acc1.Deposit(2334565766787897)
bank_acc2.Deposit(6764754789349845689)
bank_acc2.Withdrawal(456653)
print(f"bank_acc1. name : {bank_acc1.your_name} --- last_name : {bank_acc1.your_last_name} --- job : {bank_acc1.your_job} --- balance : {bank_acc1.your_balance}")
print(f"bank_acc2. name : {bank_acc2.your_name} --- last_name : {bank_acc2.your_last_name} --- job : {bank_acc2.your_job} --- balance : {bank_acc2.your_balance}")



