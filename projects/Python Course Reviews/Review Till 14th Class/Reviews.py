import random
import requests
import time

#  Lists :

List1 = ["saeid", "oop", "ml", "ai"]
List1.insert(2, "python")
List1.append("ui")
List1.extend(["pandas", "numpy", "matplotlib"])
print(List1)

List2 = [3, 6, 66, 6666, 3.3, 1.3, 9.1 , 99, 999, 10000000000 ]
List2.reverse()
List2.sort()
print(List2)

print(random.choice(List2))
print(random.choices(List2))
print(random.uniform(3.3, 9.9))
print(random.randint(3, 9))





List3 = ["Telegram_Bot", "Instagram", "YouTube", 21]
List3.remove(21)
print(List3)

if "Telegram_Bot" in List3:
    for x in List3:
        print(x, type(x))
        print(x, "check")

#  Inputs ===>>> Loops ====>>>> While :

Username = str(input("Enter Your Username : "))
while Username != "saeiddehghan":
    print("This is Wrong, Please Retry")
    Username = str(input("Enter Your Username : "))

Password = int(input("Enter Your Password : "))
while Password != 6969669:
    print("This is False")
    Password = int(input("Enter Your Password : "))

Phone_Number = int(input("Enter Your Phone Number : "))
while Phone_Number != 9103980037:
    print("Wrong Phone Number")
    Phone_Number = int(input("Enter Your Phone Number"))

Email_Adress = str(input("Enter Your Email Adress : "))
while Email_Adress != "saeiddehghanbusiness@gmail.com":
    print("Wrong Structure, Retry")
    Email_Adress = str(input("Enter Your Email Adress : "))

#  requests :

url1 = "https://www.samsung.com/us/mobile/galaxy-fold/"
data1 = requests.get(url1)
print(data1.text)

url2 = "https://gadgets.ndtv.com/samsung-galaxy-fold-12084#:~:text=Samsung%20Galaxy%20Fold%20is%20powered,Quick%20Charge%202.0%20fast%20charging."
data2 = requests.get(url2)
data2_j = data2.json()
print(data2_j)

Token = "8fb3142b589b277713e3955ffb213233"
url = f"https://api.openweathermap.org/data/2.5/weather?lat=35&lon=51&appid={Token}"
data = requests.get(url)
dataj = data.json()
print(data_j["weather"][0]["main"])
print(data_j["coord"]["lon"])


