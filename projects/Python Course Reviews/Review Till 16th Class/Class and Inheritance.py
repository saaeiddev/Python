class Bank():
    def __init__(self, name, lastname, ncode, balance):
            self.name = name 
            self.lastname = lastname 
            self.ncode = ncode 
            self.balance = balance
            
b1 = Bank("reza", "shahi", 339999343213, 3000000000)
print(b1) # b1 ===> Object at class ===> class Bank()
print(f" b1. name : {b1.name} --- lastname : {b1.lastname} --- ncode : {b1.ncode} --- balance : {b1.balance}")


class Point():
    def __init__(self, x, y):
        self.x = x 
        self.y = y 
        
    def Distance(self, other):
        x = self.x - other.x 
        y = self.y - other.y 
        distance = ((x**2) + (y**2) ** (1/2))
        return distance 
    
    def Perimeter(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        perimeter = (a**2) + (b**2)
        return perimeter
    
    def Space(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        space = a * b 
        return space
    
p1 = Point(6,9)
print(p1)
p2 = Point(6,6)
print(p2)
p3 = Point(3,3)
print(p3)


distance = p1.Distance(p2)
print(distance)

space = p1.Space(p2)
print(space)

perimeter = p1.Perimeter(p2)
print(perimeter)

class PointX(Point):
    
    def __init__(self, x, y, z):
        super().__init__(x, y)
        
        self.x = x 
        self.y = y 
        self.z = z 
        
    def Volume_Sphere(self, other): # r = 6 * in farsi : shoae dayere
        x = abs(self.x - other.x)
        y = abs(self.y - other.y)
        z = abs(self.z - other.z)
        volume = (4/3)*3.14*(6**3)
        return volume
    
    def Volume_Cube(self, other): # a = 9 * in farsi : azlae mokaab
        x = abs(self.x - other.x)
        y = abs(self.y - other.y)
        z = abs(self.z - other.z)
        volume_cube = 9**3
        return volume_cube 
        
    def Distance(self, other):
        x = self.x - other.x 
        y = self.y - other.y 
        distance = ((x**2) + (y**2) ** (1/2))
        return distance 
        

    
    def Perimeter(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        perimeter = (a**2) + (b**2)
        return perimeter
    
    def Space(self, other):
        a = abs(self.x - other.x)
        b = abs(self.y - other.y)
        space = a * b 
        return space
        
        
px1 = PointX(3,6,9)
px2 = PointX(6,6,6)
volume = px1.Volume_Sphere(px2)
print(volume)

px3 = PointX(1,7,10)
px4 = PointX(7,9,9)
volume_cube = px3.Volume_Cube(px4)
print(volume_cube)



    