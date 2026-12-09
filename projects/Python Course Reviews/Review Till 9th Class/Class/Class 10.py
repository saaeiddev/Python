class Weapons():
    def __init__(self, weapon_name, bullet_capacity, long_distance, aim):
        self.weapon_name = weapon_name
        self.bullet_capacity = bullet_capacity
        self.long_distance = long_distance
        self.aim = aim

weapon1 = Weapons("FGM-148 Javelin", 100, 100000, 60)
weapon2 = Weapons("M2 Browning", 300, 10000000, 100)
print(f"name : {weapon1.weapon_name} --- capacity : {weapon1.bullet_capacity} --- long_distance : {weapon1.long_distance} --- aim : {weapon1.aim}")
print(f"name2 : {weapon2.weapon_name} --- capacity2 : {weapon2.bullet_capacity} --- long_distance2 : {weapon2.long_distance} --- aim2 : {weapon2.aim}")



