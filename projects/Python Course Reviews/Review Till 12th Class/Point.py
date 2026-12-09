class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        #self.z = z


    def __str__(self):
        return f" x : {self.x}    y : {self.y}"


    def Distance(self, other):
        x = self.x - other.x
        y = self.y - other.y
        number = ( ((x**2) + (y**2)) ** (1/2))
        return number
