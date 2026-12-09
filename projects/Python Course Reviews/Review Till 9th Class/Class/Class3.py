class Plane():
    def __init__(self, engine, speed, acceleration):
        self.engine = engine
        self.speed = speed
        self.acceleration = acceleration


plane1 = Plane("McDonnell Douglas F-15 Eagle", 10000000, 10000000000)
plane2 = Plane("HAL Tejas Fighter Jet", 3243454635, 345654635435345)
print(f"engine : {plane1.engine} ---speed : {plane1.speed} ---acceleration : {plane1.acceleration}")
print(f"engine : {plane2.engine} ---speed : {plane2.speed} ---acceleration : {plane2.acceleration}")

