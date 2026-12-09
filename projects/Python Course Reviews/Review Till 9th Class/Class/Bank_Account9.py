class Saeidbanks():
    def __init__(self, name, lastname, profession, balance):
        self.name = name
        self.lastname = lastname
        self.profession = profession
        self.balance = balance

    def Deposit(self, number):
        if number > 0:
            self.balance += number

    def Withdrawal(self, number):
        if self.balance >= number + 10 and number > 0:
            self.balance -= number

    def Money_Transfer(self, Saeidbanks, number):
        self.Withdrawal(number)
        Saeidbanks.Deposit(number)



ba1 = Saeidbanks("donald", "europe", "general_manager", 10) # ba1 =====>> Bank Account 1
ba2 = Saeidbanks("david", "young", "financial_manager", 100) # ba2 =====>> Bank Account 2
ba3 = Saeidbanks("leonardo", "great", "master_general_manager", 1000000) # ba3 =====>> Bank Account 3
ba4 = Saeidbanks("paul", "jounior", "advocate", 200) # ba4 =====>> Bank Account 4
ba5 = Saeidbanks("jackson", "high", "programmer", 18) # ba5 =====>> Bank Account 5
ba6 = Saeidbanks("Ludvic", "louis", "seller", 19) # ba6 =====>> Bank Account 6


ba1.Deposit(10)
ba2.Withdrawal(90)
ba3.Deposit(100000000000000)
ba4.Deposit(666696996969)
ba5.Deposit(900)
ba6.Deposit(1000)


print(f"ba1. name : {ba1.name} -- lastname : {ba1.lastname} --- profession : {ba1.profession} --- balance : {ba1.balance}")
print(f"ba2. name : {ba2.name} -- lastname : {ba2.lastname} --- profession : {ba2.profession} --- balance : {ba2.balance}")
print(f"ba3. name : {ba3.name} -- lastname : {ba3.lastname} --- profession : {ba3.profession} --- balance : {ba3.balance}")
print(f"ba4. name : {ba4.name} -- lastname : {ba4.lastname} --- profession : {ba4.profession} --- balance : {ba4.balance}")
print(f"ba5. name : {ba5.name} -- lastname : {ba5.lastname} --- profession : {ba5.profession} --- balance : {ba5.balance}")
print(f"ba6. name : {ba6.name} -- lastname : {ba6.lastname} --- profession : {ba6.profession} --- balance : {ba6.balance}")

