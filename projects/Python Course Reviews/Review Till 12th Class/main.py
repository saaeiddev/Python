class A():       # in farsi : *** mafhoom ers bari ****

    def __init__(self):
        self.x = 10
        self.y = 12
        self.u = 20

class B(A):

    def __init__(self):
        super().__init__() # in farsi : *** agar bekhahad az vizhegi hayeh valed ers bari konad az super().__init__() estefade mikonim ***
        self.x = 5
        self.y = 2
        self.o = 19

class C(B):

    def __init__(self):
        super().__init__()
        self.x = 0
        self.y = 2
        self.h = 3

class D(C):

    def __init__(self):
        super().__init__()
        self.x = 15
        self.y = 18
        self.z = 7
        self.u = 6


d1 = D()
print(d1.x)
print(d1.y)
print(d1.z)


