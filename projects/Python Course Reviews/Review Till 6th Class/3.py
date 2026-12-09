import random

Name = "saeid" 
for x in Name:
    print((random.choices(Name)))
    print((random.choice(Name)))
    
F = "saeid dehghan business management"
for x in F:
    print(random.choice(x))
    print(random.choices(x))
    print(ord(random.choice(x)))
    print(ord(random.choices(x)))