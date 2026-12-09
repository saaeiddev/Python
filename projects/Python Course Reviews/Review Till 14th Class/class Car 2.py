class Car():
    def __init__(self, brand, model, year, topspeed):
        self.brand = brand
        self.model = model
        self.year = year
        self.topspeed = topspeed
        self.fullbak = 1000
        self.fuel = 0
        self.x = 0
        self.y = 0
        self.z = 0



    def Full_Fuel(self, number):
        if number <= self.fullbak - self.fuel:
            number += self.fuel

    def Move_X(self, number):
        if number >0:
            self.x += number

    def Move_Y(self, number):
        check = number * 0.1 # Farsi : Tedad Vahed Masrafi Benzin
        if self.fuel > check:

            self.y += number

    def Move_Z(self, number):
        if number >0:
            self.z += number


car1 = Car("BMW", "Z-4", 2003, 6000000)


print(car1)
print(car1.model)


car1.Full_Fuel(900)
car1.Move_X(10)
car1.Move_Y(19)
car1.Move_Z(21)


car1.Full_Fuel(18)


print(car1.fullbak)
print(car1.x)
print(car1.y)
print(car1.z)


