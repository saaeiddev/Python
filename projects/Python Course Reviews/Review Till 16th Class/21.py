d1 = {
    "a" : {
        "a1":["a", "b", "c", "d"],
        "b1":["ba", "bb", "bc", "bd"]
    },
    "b" : {
        "b":["b", "c", "d", "e"],
        "b2":["aa", "bb", "cc", "dd"]
    }
}
d2 = {
    (1234, 5678):"Iran",
    (6666, 9999):"America"
}
print(type(d1))
print(d1.keys())
print(d1.values())
print(d2)
print(d2.keys())
print(d2.values())
print((1234, 5678))
print((6666, 9999))

# Data

Name = str(input("Enter Your Name : "))
while Name != "saeidintelligent":
    print("This is Wrong, Please Retry")
    Name = str(input("Enter Your Name : "))
Lastname = str(input("Enter Your LastName : "))
while Lastname != "Talent":
    print("No, It's Not")
    Lastname = str(input("Enter Your LastName : "))
Username = str(input("Enter Your Username : "))
while Username != "saeidintelligencess":
    print("This is Incorrect, Please Retry")
    Username = str(input("Enter Your Username : "))
Password = int(input("Enter Your Password : "))
while Password != 999:
    print("Wrong Password, Please Retry")
    Password = int(input("Enter Your Password : "))
Phone_Number = int(input("Enter Your Phone Number : "))
while Phone_Number != 9333645026:
    print("Wrong Phone Number, Please Retry")
    Phone_Number = int(input("Enter Your Phone Number : "))
Email_Address = str(input("Enter Your Email Address : "))
while Email_Address != "saeidintelligence@outlook.com":
    print("Wrong Email and structure, Please Retry")
    Email_Address = str(input("Enter Your Email Address : "))

class A():
    def __init__(self):
        self.x = 0
        self.y = 0

class B(A):
    def __init__(self):
        super().__init__() # inheritance
        self.x = 0
        self.y = 0

class C(B):
    def __init__(self):
        super().__init__() # inheritance
        self.x = 0
        self.y = 0

print(A)
print(B)
print(C)


class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

class S_Point(Point):
    def __init__(self, x, y):
        super().__init__(x, y) # inheritance
        self.x = x
        self.y = y
        self.z = z

print(S_Point)

class Bank():
    def __init__(self, name, lastname, ncode, balance):
        self.name = name
        self.lastname = lastname
        self.ncode = ncode
        self.balance = balance
        self.max_money = 10000000000000000000000

    def Deposit(self, number):
        if number > 0:
            self.balance += number

    def Withdrawal(self, number):
        if number >= self.balance:
            self.balance - number


b1 = Bank("ali", "ghodrati", 366999, 700 )
b1.Deposit(333)
b1.Withdrawal(100)
print(b1.balance)
print(f" b1. name : {b1.name} --- lastname : {b1.lastname} --- ncode : {b1.ncode} --- balance : {b1.balance}")



file = open("saeidintelligent.txt", "w+")
file.write("saeid, smart, intelligent, talented")
file.close()

file_1 = open("saeidintelligence.txt", "a+")
file_1.write("Greatest Future Is Yours And You Have To Get It")
file_1.close()

import random
print(random.randint(10, 18))
print(random.uniform(3.6, 6.9))













