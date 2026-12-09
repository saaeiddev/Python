import random
import time as t
List_1 = ["saeid", "pl", "dehghan", "ide"]

print("h" in List_1) # ===> Flase
print("pl" in List_1) # ===> True

if "ide" in List_1:
    print("Yes, This is 'ide'")
else:
    print("No, Not")

for i in List_1:
    print(random.choice(List_1))
    print(random.choices(List_1))

List_2 = [110, 130, 116, 90, 65, 120, 115, 92]
List_3 = ["a", "b", "c", "d", "e"]

for x in List_2:
    if type(x) == int and x >21:
        print(random.choices(List_2))
        print(random.choice(List_2))
    else:
        print("Rewrite Your Command")


for memberi in List_2:
    for memberii in List_3:
        print(memberi, memberii)
        print(chr(memberi), memberii)
        t.sleep(2)

