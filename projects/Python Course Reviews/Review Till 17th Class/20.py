class Car():
    def __init__(self, brand, model, engine, speed): # Attributes
        self.brand = brand
        self.model = model
        self.engine = engine
        self.speed = speed
        self.fuel = 10
        self.topspeed = 300000
        self.full_fuel = 10000

    def Full_Gas(self, number): # Methods
        if number > 0:
            number += self.fuel


c1 = Car("Tesla", "S", "Tesla_E", 66666666)
print(c1)
print(f" c1.brand : {c1.brand} ---- c1.model : {c1.model} ----- c1.engine : {c1.engine} ---- c1.speed : {c1.speed}")
update_1 = c1.Full_Gas(700)
print(update_1)



