class Saeidbank():
    def __init__(self, name, lastname, job,  balance):
        self.name = name
        self.lastname = lastname
        self.job = job
        self.balance = balance

    def Deposit(self, number):
        if number >0:
            self.balance += number

    def Withdrawal(self, number):
        if self.balance >= number + 10 and number > 0:
            self.balance -= number

    def Money_Transfer(self, Saeidbank, number):
        self.Withdrawal(number)
        Saeidbank.Deposit(number)


acc1 = Saeidbank("john", "oxford", "financialmanager", 1000000)
acc2 = Saeidbank("mike", "newman", "manager", 1000000)
acc3 = Saeidbank("henry", "hill", "seller", 10000000000)

print(f"acc1. name : {acc1.name} --- acc1. lastname : {acc1.lastname} --- acc1. job : {acc1.job} --- acc1. balance : {acc1.balance}")
print(f"acc2. name : {acc2.name} --- acc2. lastname : {acc2.lastname} --- acc2. job : {acc2.job} --- acc2. balance : {acc2.balance}")
print(f"acc3. name : {acc3.name} --- acc3. lastname : {acc3.lastname} --- acc3. job : {acc3.job} --- acc3. balance : {acc3.balance}")

print(acc1.Deposit(342355523))
print(acc2.Deposit(32456789))
print(acc3.Deposit(78653))
