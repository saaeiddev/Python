class Eye(): # class : 1. Attributes 2. Methods
    def __init__(self, color, size, distance, number): # Attributes
        self.color = color
        self.size = size
        self.distance = distance
        self.number = number


eye1 = Eye("Brown", 10, 4.0, 6) # eye1 is a object, Object At class Eye():
print(eye1)
print(f" eye1. color : {eye1.color} --- size : {eye1.size} --- distance : {eye1.distance} --- number : {eye1.number}")
