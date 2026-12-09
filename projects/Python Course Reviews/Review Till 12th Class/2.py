class Point():
    def __init__(self, x, y): # These Are Attributes x ,y
        self.x =x
        self.y =y
        # self.z = z


    def Distance(self, other):
        x = self.x - other.x
        y = self.y - other.y
        number = (( (x**2) + (y**2)) ** (1/2))
        return number

    def Space(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        space = a * b
        return space

    def Perimeter(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        perimeter = (a**2) + (b**2)
        return perimeter

    def E_Point(self, other):


point1 = Point(3,9)
print(point1)
point2 = Point(9,9)
print(point2)
s = point1.Space(point2) # s ===>>> Space
print(s)
p = point1.Perimeter(point2) # p ===>>> Perimeter
print(p)
d = point1.Distance(point2) # d ===>>> Distance
print(d)
