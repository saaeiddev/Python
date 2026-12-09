class Car():
    def __init__(self, brand, model, color, fuel_opacity):
        self.brand = brand
        self.model = model
        self.color = color
        self.fuel_opacity = fuel_opacity
        self.max_f = 1000

    def Full_Fuel(self, litr):
        if litr > 0:
            self.fuel_opacity += litr
        else:
            pass

c1 = Car("bmw", "z-4", "red", 360)

print(f" c1.brand : {c1.brand} -- model : {c1.model} -- color : {c1.color} -- fuel opacity : {c1.fuel_opacity}")

gas = c1.Full_Fuel(300)
print(c1.fuel_opacity)
gas2 = c1.Full_Fuel(100)
print(c1.fuel_opacity)

