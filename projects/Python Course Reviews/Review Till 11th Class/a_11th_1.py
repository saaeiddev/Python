class A():
    def __init__(self):
        self.x = 10
        self.y = 20
class B(A):
    def __init__(self):
        super().__init__()
        self.x = 100
        self.y = 50
        self.u = 60

class C(A):
    def __init__(self):
        super().__init__()
        self.z = 10
        self.o = 30
class D(B,C):
    def __init__(self):
        super().__init__()
        self.y = 10
        self.o = 7
        self.h = 9

d1 = D()

print(d1.x)
print(d1.y)
print(d1.o)
print(d1.h)


