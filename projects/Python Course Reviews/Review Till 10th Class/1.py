class Car():
    def __init__(self, engine_power, model, color):
        self.engine_power = engine_power
        self.model = model
        self.color = color
        self.full_bak = 100
        self.bak = 90
        self.x = 0
        self.y = 0

class Taxi(Car):
    def __init__(self, model, year, engine, li):
        super().__init__(model, year, engine) #Super
        self.li = li

    def Full_Fuel(self, number):
        self.bak += number + 10

    def __str__(self):
        return super().__str__()+f" li : {self.li}"

    def X_Movement(self, number_x):

        check = abs(number_x * 0.1) #==== >> ***abs***
        if self.bak >= check:
            self.x += number_x
            self.bak -= check
        else:
            move_number = self.bak * 10
            if number > 0:
                self.x += move_number
            elif number < 0:
                self.x -= move_number
                self.bak = 0

taxi1 = Taxi("benz", 200, "yellow", "darous")
print(taxi1) # Taxi az Car() Ers mibarad # Class Car()
taxi1.Full_Fuel(20)
print(taxi1.bak)
taxi1.X_Movement(30)
print(taxi1.x)
