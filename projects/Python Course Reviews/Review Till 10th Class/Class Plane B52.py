class Plane():
    def __init__(self, name, model, wingspan, topspeed, length, weight, enginetype):
        self.name = name
        self.model = model
        self.wingspan = wingspan
        self.topspeed = topspeed
        self.length = length
        self.weight = weight
        self.enginetype = enginetype
        self.maxfuelcapacity = 10000
        self.fuel = 366
        self.x = 0
        self.y = 0
        self.z = 0

    def Full_Fuel(self, number): # This Is A Method For Class
        if number<= self.maxfuelcapacity - self.fuel:
            self.fuel -= number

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


plane1 = Plane("Boeing B-52 Stratofortress", "Strategic_bomber", 56, 1.046, 49, 83.250, "Pratt_&_Whitney_JT3D_&_Pratt_&_Whitney_J57")
plane1.Full_Fuel(6969696)
plane1.Move_X(33)
plane1.Move_Y(10)
plane1.Move_Z(1000)

print(f" name : {plane1.name} --- model : {plane1.model} --- wingspan : {plane1.wingspan} --- topspeed : {plane1.topspeed} --- length : {plane1.length} --- weight : {plane1.weight} --- enginetype : {plane1.enginetype}")
print(f" X : {plane1.x} --- Y : {plane1.y} --- Z : {plane1.z}")
print(f" Maximum_Fuel_Capacity : {plane1.maxfuelcapacity} ------- Fuel : {plane1.fuel}")


