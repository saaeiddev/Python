number = int(input("Enter The Number : "))
if number % 2 ==0:
    print("This is a pair number")
elif number % 3==0:
    print("N__")
else:
    print(" This is a Odd Number")

for i in range(200):
    print(i, chr(i))

a = range(10)
b = range(20)
for x in a:
    for y in b:
        print(x, y)

num = 100
for item in range(10):
    num += item
    print(num, item)
