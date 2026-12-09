class Car():
    def __init__(self, car_model, car_engine_power, car_color):
        self.car_model = car_model
        self.car_engine_power = car_engine_power
        self.car_color = car_color


car2 = Car("bmw_Z4", "BMW 5 Series 2021", "Red")

print(f"car2.model : {car2.car_model}------car2.color : {car2.car_color}------car2.engine : {car2.car_engine_power}")

