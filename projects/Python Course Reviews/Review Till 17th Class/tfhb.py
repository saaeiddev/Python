class Car():
    def __init__(self, brand, model, engine, speed):
        self.brand = brand
        self.model = model
        self.engine = engine
        self.speed = speed
        self.topspeed = 6000
        self.nfuel = 0
        self.maxfuel = 3000
        self.x = 0
        self.y = 0
        self.z = 0

    def X_movment(self, number_x):
        if number_x > 0:
            number_x += self.x
        else:
            pass
    def Y_movment(self, number_y):
        if number_y > 0:
            number_y += self.y
        else:
            pass
    def Z_movment(self, number_y):
        if number_y > 0:
            number_y += self.z
        else:
            pass

    def Full_Fuel(self, number_l):
        if number_l > self.nfuel:
            number_l += self.nfuel
        else:
            pass



c_1 = Car("Tesla", "S", "Tesla_E", 676999) # c_1 ===> Object at class ===> class Car()

print(c_1)
print(c_1.brand)
print(c_1.model)
print(c_1.engine)
print(c_1.speed)

print(f" c_1 brand : {c_1.brand} --- model : {c_1.model} --- engine : {c_1.engine} --- speed ; {c_1.speed}")


xm = c_1.X_movment(20)
ym = c_1.Y_movment(21)
zm = c_1.Z_movment(22)


print(xm)
print(ym)
print(zm)

