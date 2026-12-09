import random
List = ["saeid", "dehghan", "Business_Management"]
print(" ".join(List))

List2 = [3, 333, 369, 999, 999999]
for x in List2:
    if x + 100> 9000:
        print(chr(random.randint(100, 9000)))
        print(random.choice(List))
        print(random.choices(List))
    else:
        for x in List2:
            print("check", type(x))
            
            
if not 666 in List2:
    print("Not")
else:
    print("Yes this is here")
    
