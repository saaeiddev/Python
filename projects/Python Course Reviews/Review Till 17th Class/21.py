class A():
    def __init__(self, x, y, z): # Attributes
        self.x = x
        self.y = y
        self.z = z

class B(A):
    def __init__(self, x ,y , z, t):  # Attributes
        super().__init__(x, y, z) # Inheritance
        self.x = x
        self.y = y
        self.z = z
        self.t = t

class C(B):
    def __init__(self, x, y, z, t, s): # Attributes
        super().__init__(x ,y ,z ,t)  # Inheritance
        self.x = x
        self.y = y
        self.z = z
        self.t = t
        self.s = s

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

a_1 = A(10, 18, 20)
b_1 = B(18, 19, 20 , 21)
c_1 = C(12, 14, 18, 20, 21)
chngee = c_1.Change(18)
print(chngee)


print(a_1)
print(b_1)
print(c_1)

