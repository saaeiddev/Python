class Point():
    def __init__(self, x, y, z, t): # Our Attributes
        self.x = x
        self.y = y
        self.z = z
        self.t = t

    def Distance(self, other): # Our Method
        x = self.x - other.x
        y = self.y - other.y
        z = self.z - other.z
        t = self.t - other.t
        distance = ((x**2) + (y**2) + (z**2) + t) ** (1/2)
        return distance

    def Space(self, other): # Our Method
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        c = abs(self.z - other.z)
        d = abs(self.t - other.t)
        space =  a * b * c * d
        return space

    def Perimeter(self, other): # Our Method
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        c = abs(self.z - other.z)
        d = abs(self.t - other.t)
        perimeter = (a**2) + (b**2) + (c**2) + (d**2)
        return perimeter


class Point_XX(Point): # Inheritance ===> in farsi : ers bari kardan
    def __init__(self, x, y, z, t, dd):
        super().__init__(x, y, z, t) # in farsi : baraye in ke az vizhegi haye valed ash ers bari konad
        self.x = x
        self.y = y
        self.z = z
        self.t = t
        self.dd = dd


print(Point_XX) #Inheritance ===> in farsi : ers bari kardan

p_1 = Point(3, 6, 16, 20)
p_2 = Point(3, 3, 6, 6)
p_3 = Point(6, 6, 6, 6)
p_4 = Point(3, 6, 9, 9)

distance1 = p_1.Distance(p_2)
distance2 = p_3.Distance(p_4)

print(distance1)
print(distance2)

space1 = p_1.Space(p_2)
space2 = p_3.Space(p_4)

print(space1)
print(space2)

perimeter1 = p_3.Perimeter(p_4)
perimeter2 = p_2.Perimeter(p_1)

print(perimeter1)
print(perimeter2)




