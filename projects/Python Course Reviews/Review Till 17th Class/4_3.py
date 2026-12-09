import random

str = ""

for i in range(21):
    number = random.randint(63, 100)
    word = chr(number)
    str+= word
    print(str)



