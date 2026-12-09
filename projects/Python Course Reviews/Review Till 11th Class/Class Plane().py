class Plane(): # Class : 1. Attributes 2. Methods
    def __init__(self, name, model, type, enginetype, topspeed): #======>>> These Are Attributes for Class
        self.name = name
        self.model = model
        self.type = type
        self.enginetype = enginetype
        self.topspeed = topspeed
        self.max_fuel_capacity = 10000000
        self.fuel = 100
        self.x = 0
        self.y = 0
        self.z = 0

    def Full_Fuel(self, number):
        if number > 0:
            self.fuel += number
        else:
            pass


    def Move_X(self, number):

        check = abs(number * 0.1) # ==== >> ***abs***
        if self.fuel >= check:
            self.x += number
            self.fuel -= check
        else:
            move_number = self.fuel * 10
            if number > 0:
                self.x += move_number
            elif number < 0:
                self.x -= move_number
                self.fuel = 0

    def Move_Y(self, number):
        if number > 0:  # ====>> *Farsi : *agar number ***manfi*** nabood yani Mosbat
            self.y += number

    def Move_Z(self, number):
        if number > 0:
            self.z += number

plane1 = Plane("General Dynamics F-111 Aardvark", "F-111 Aardvark", "Attack aircraft", "Turbofan", "2.655 km/h")

plane1.Full_Fuel(9999)
plane1.Move_X(66767)
plane1.Move_Y(696969)
plane1.Move_Z(111111)

print(plane1)
print(f" plane1. name : {plane1.name} ---  model : {plane1.model} ---  type : {plane1.type} ---  enginetype : {plane1.enginetype} ---  topspeed : {plane1.topspeed}")
print(plane1.x)
print(plane1.y)
print(plane1.z)
