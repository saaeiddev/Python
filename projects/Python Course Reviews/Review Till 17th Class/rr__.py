num_start = int(input(" Enter The Start Number : "))
num_end = int(input(" Enter The End Number : "))

for i in range(num_start, num_end):
    print(i, "OK")

num_start1 = int(input(" Enter The Start Number : "))
num_end1 = int(input(" Enter The End Number : "))

for x in range(num_start1, num_end1):
    if x % 2==0:
        x += 1
        print("Yes")
    else:
        print("No")
