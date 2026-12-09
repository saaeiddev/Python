class Plane():
    def __init__(self, name, model, type, enginepower, enginetype, length, weight, topspeed): #These Are Attributes for class *(Plane Class)*
        self.name = name
        self.model = model
        self.type = type
        self.enginepower = enginepower
        self.enginetype = enginetype
        self.length = length
        self.weight = weight
        self.topspeed = topspeed
        self.max_fuel_capacity = 100000
        self.fuel = 690
        self.x = 0
        self.y = 0
        self.z = 0

    def Full_Fuel(self, number):
        if number > 0:
            self.fuel += number

    def Move_X(self, number):
        check = abs(number * 0.1)  # ==== >> ***abs***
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

plane1 = Plane("Northrop Grumman B-2 Spirit", "Northrop Grumman B-2 Spirit", "Stealth bomber", 100000000000, "Turbo Fan & General Electric 118", 36336, 33456774, "1.010 km/h")
plane1.Move_X(34567)
plane1.Move_Y(3696969)
plane1.Move_Z(32456789)
plane1.Full_Fuel(600000)

print(f" name : {plane1.name} --- model : {plane1.model} --- type : {plane1.type} --- engine power : {plane1.enginepower} --- engine type : {plane1.enginetype} --- length : {plane1.length} --- weight : {plane1.weight} --- topspeed : {plane1.topspeed}")
print(f" X : {plane1.x} --- Y : {plane1.y} --- Z : {plane1.z}")
print(f" Fuel : {plane1.fuel}")
print(plane1) # This is a ***Object*** at Class ======>>> Object at Plane(): ====>>> class Plane()





