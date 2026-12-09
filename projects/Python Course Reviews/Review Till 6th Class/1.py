
import random

print(random.randint(3333, 9999))
print(random.uniform(3.33, 9.99))

List = ["saeid", "dehghan", "python", "php"]
random.shuffle(List)
print(List)


print(random.choices(List))
print(random.choice(List))

List2 = ["pyy", "web2py", "chainer", "Boost", "pandas"]
List2.append("django")
List2.extend(["TensorFlow", "PyTorch", 2020, 2021])
List2.insert(4, "FastText")
print(List2)

List3 = [6434, 6547434, 9786544 ,9668990876, 9765324]
List3.reverse()
List3.sort()
print(List3)