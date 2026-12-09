class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f" x : {self.x} --- y : {self.y}"

    def Distance(self, other): # ======>>> Distance : in farsi : *fasele*
        x = self.x - other.x
        y = self.y - other.y
        number = (( (x**2) + (y**2)) ** (1/2))
        return number

    def Space(self, other): # ======>>> Space : in farsi : *masahat*
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        space = a *b
        return space

    def Perimeter(self, other): # ======>>> Perimeter : in farsi : *mohit*
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        perimeter = (a*2) + (b*2)
        return perimeter

    def E_Point(self, other):



point1 = Point(10, 11)
print(point1)
point2 = Point(6, 9)
print(point2)
f = point1.Distance(point2)
print(f)
s = point1.Space(point2) # ======>>> *masahat*
print(s)
p = point1.Perimeter(point2) # ======>>> *mohit*
print(p)

# helps :


print(help(point1))
print(help(point2))