class Bank_Accounts():
    def __init__(self, bname, blast_name, bjob, bbalance):
        self.bname = bname # bname ===>> bank account name
        self.blast_name = blast_name  # blast_name ====>> bank account last name
        self.bjob = bjob  # bjob ====>> bank account Job
        self.bbalance = bbalance # bbalance ====>> bank account balance

    def Deposit(self, number):
        if number > 0:
            self.bbalance += number

    def Withdrawal(self, number):
        if self.bbalance >= number + 20 and number > 0:
            self.bbalance -= number

    def Money_Transfer(self, Bank_Accounts, number):
        self.Withdrawal(number)
        Bank_Accounts.Deposit(number)

bank_account1 = Bank_Accounts("saeid", "dehghan", "programmer", 1000000)
bank_account2 = Bank_Accounts("sara", "asdfs", "financial_manager", 10)
bank_account1.Deposit(648935483756)
bank_account2.Deposit(76549876543456)
print(f"bank_account1. name : {bank_account1.bname} --- last_name : {bank_account1.blast_name} --- Job : {bank_account1.bjob} --- balance : {bank_account1.bbalance}")
print(f"bank_account2. name : {bank_account2.bname} --- last_name : {bank_account2.blast_name} --- Job : {bank_account2.bjob} --- balance : {bank_account2.bbalance}")