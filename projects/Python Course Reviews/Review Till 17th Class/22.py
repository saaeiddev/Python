class A():
    def __init__(self): # Attributes
        self.x = 0
        self.y = 0
        self.z = 0

class B(A):
    def __init__(self):  # Attributes
        super().__init__() # Inheritance
        self.x = 1
        self.y = 1
        self.z = 1
        self.t = 1

class C(B):
    def __init__(self): # Attributes
        super().__init__()  # Inheritance
        self.x = 20
        self.y = 20
        self.z = 20
        self.t = 20
        self.s = 20

    def Change(self, number): # Method
        if number > 10:
            e = x ** y
            print(e)
        elif number > 11:
            d = y ** z
            print(d)
        elif number > 20:
            u = z ** t
            print(u)
        else:
            print(x * y * z * t)


print(A)
print(B)
print(C)

# a_1 = A()
# b_1 = B()
c_1 = C()
chngee = c_1.Change(11)
print(chngee)





