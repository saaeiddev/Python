class Car():
    def __init__(self, brand, model, year, topspeed):
        self.brand = brand
        self.model = model
        self.year = year
        self.topspeed = topspeed
        self.fullbak = 1000
        self.bak = 0
        self.x = 0
        self.y = 0
        self.z = 0

    def Full_Fuel(self, number):
        if number <= self.fullbak - self.bak:
            self.bak += number

    def X_Movement(self, number):
        if number >0:
            self.x += number

    def Y_Movement(self, number):
        if number >0:
            self.y += number

    def Z_Movement(self, number):
        if number>0:
            self.z += number



car1 = Car("BMW", "Z-4", 2004, 9000000)
print(car1) # object at class car
print(f" car1.    brand : {car1.brand}      model : {car1.model}      year : {car1.year}      topspeed : {car1.topspeed} ")
car1.Full_Fuel(969)
car1.X_Movement(18)
car1.Y_Movement(19)
car1.Z_Movement(20)
print(car1.x)
print(car1.y)
print(car1.z)
print(car1.bak)

