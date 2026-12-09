import random
a = 10
j = type(a)
print(j)
b = 1.2
f = type(b)
print(f)

a = int(input("Enter The First Number : "))
b = int(input("Enter The Second Number : "))

for i in range(a, b):
    print(chr(i), "Check")

c = random.randint(a, b)

for x in range(c):
    print(x)


