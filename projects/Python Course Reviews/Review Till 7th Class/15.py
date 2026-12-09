
def Power(number1, number2):
    number3 = number1 ** number2
    print(number3)

Power(100, 100)

import random

List_2 = [135, 110, 111, 140, 150, 160]

for x in List_2:
    print(chr(random.choice(List_2)))
    print(random.randint(115, 130))

List_3 = [111, 120, 129, 100, 99, 190]

for i in List_3:
    if random.choice(List_3) > 100:
        print(chr(i), i)
    else:
        for i in List_3:
            print(random.randint(100, 109) + random.randint(100, 120))

import requests


url = "https://www.digikala.com"
data = requests.get(url)
print(data.text)



