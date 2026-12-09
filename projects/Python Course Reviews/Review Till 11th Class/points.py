class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def Distance(self, other):
        x = self.x - other.x
        y = self.y - other.y
        distance = (( (x**2) + (y**2)) ** (1/2))
        return distance

    def Space(self, other):
        a = abs(self.x - other.x) # a ===>>> Width
        b = abs(self.y - other.y) # b ===>>> Length
        space = a * b # Area Or Space Of The Rectangle
        return space

    def Perimeter(self, other):
        a = abs(self.x - other.x) # a ===>>> Width
        b = abs(self.y - other.y) # b ===>>> Length
        perimeter = (a**2) + (b**2) # Perimeter Or Surroundings Of The Rectangle
        return perimeter

point1 = Point(3,6)
print(point1)
point2 = Point(6,9)
print(point2)


distance = point1.Distance(point2)
print(distance)

space = point1.Space(point2)
print(space)

perimeter = point1.Perimeter(point2)
print(perimeter)

print(help(point1))
print(help(point2))