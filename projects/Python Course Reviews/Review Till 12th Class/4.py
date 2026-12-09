class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def Distance(self, other):
        x = self.x - other.x
        y = self.y - other.y
        distance = (((x**2) + (y**2) ** (1/2))
        return distance

    def Space(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        space = a * b
        return space

    def Perimeter(self, other):
        a = abs(self.x -other.x)
        b = abs(self.y - other.y)
        perimeter = (a**2) + (b**2) + 2*a*b
        return perimeter

point1 = Point(10, 18)
point2 = Point(16, 19)

space = point1.Space(point2)
print(space)

distance = point1.Distance(point2)
print(distance)

perimeter = point1.Perimeter(point2)
print(perimeter)
