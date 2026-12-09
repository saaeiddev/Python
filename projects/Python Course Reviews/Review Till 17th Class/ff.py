def Old_Game(p1, p2):
    if p1 == "s" and p2 == "g":
        print("p1 won")
    elif p1 == "s" and p2 == "k":
        print("p2 won")
    elif p1 == "g" and p2 == "k":
        print("p1 won")
    elif p1 == "g" and p2 == "s":
        print("p2 won")
    elif p1 == "k" and p2 == "s":
        print("p1 won")
    elif p1 == "k" and p2 == "g":
        print("p2 won")
    elif p1 == p2:
        print("This is Equal")
    else:
        print("Please Play Again")

Old_Game("s", "g")
Old_Game("k", "s")

Gender = str(input(" Enter Your Gender : "))
Age = int(input(" Enter Your Age : "))

if Gender == "Male" and Age >= 18:
    print("You Can Enter")
elif Gender == "Female" and Age == 18:
    print("You Can Also Enter")
else:
    print("No")

def Power_Func(a, b):
    c = a ** b
    print(c)

Power_Func(3, 9)
Power_Func(6, 6)

# number_1 = Power_Func(6, 6)
# number_2 = Power_Func(number_1, 9)
# print(number_2)



import random

List_x = ["saeid", "smart", 999, "universal", "intelligence"]
a_1 = random.shuffle(List_x)
print(a_1)


