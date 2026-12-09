class A():
    def __init__(self):
        self.x = 0
        self.y = 0
        self.z = 0

class B(A):
    def __init__(self):
        super().__init__()
        self.x = 0
        self.y = 0
        self.z = 0

class C(B):
    def __init__(self):
        super().__init__()
        self.x = 0
        self.y = 0
        self.z = 0
        
print(C)
print(B)