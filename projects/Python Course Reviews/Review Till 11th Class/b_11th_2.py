class Car():
    def __init__(self, brand, model, productionyear, topspeed):
        self.brand = brand
        self.model = model
        self.productionyear = productionyear
        self.topspeed = topspeed

    def __add__(self, other): # This is A *** Magic Method *** Magic Methods
        return self.topspeed + other.topspeed

    def __sub__(self, other): # This is A *** Magic Method *** Magic Methods
        return self.topspeed - other.topspeed

    def __mul__(self, other): # This is A *** Magic Method *** Magic Methods
        return self.topspeed * other.topspeed

    def __lt__(self, other): # This is A *** Magic Method *** Magic Methods
        return self.topspeed < other.topspeed

car1 = Car("bmw", "Z-4", 2009, 345378538)

car2 = Car("benz", "S500", 2010, 3000000)

print(f"car1. brand : {car1.brand} --- model : {car1.model} --- productionyear : {car1.productionyear} --- topspeed : {car1.topspeed}")

print(car1 + car2)
print(car1 - car2)
print(car1 < car2)
print(car1 > car2)

