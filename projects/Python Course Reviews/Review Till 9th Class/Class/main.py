class Bank_Account():
    def __init__(self, name, last_name, balance_Account):
        self.name = name
        self.last_name = last_name
        self.balanc_Account = balance_Account


bank1 = Bank_Account("saeid", "dehghan", 1000000)


print(f"bank1.name : {bank1.name}------- bank1.balance_Account : {bank1.balanc_Account}")

