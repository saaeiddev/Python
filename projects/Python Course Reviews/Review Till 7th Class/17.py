import random
List = ["saeid", "dehghan", "python", "java"]

if "saeid" in List:
    for x in List:
        print(random.choice(List))
        print(random.choices(List))


else:
    print("Yepp")

print(random.randint(3, 10))
print(random.uniform(6.3, 9.9))

List1 = [1, 2, 4, 4564, 3245345, 5645674565467, 3456789765466767765]
List1.reverse()
List1.sort()
List1.insert(1, 9)
print(List1)
List2 = ["python", "java", "kotlin", "php"]
List2.insert(1, "Django")
List2.append("NetworkX")
List2.extend(["vscode", "pycharm"])
print(List2[1].isupper())
print("  ".join(List2))
