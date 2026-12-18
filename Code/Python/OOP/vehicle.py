class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
        
car1 = Vehicle(250, 70000)
print(car1.max_speed)
print(car1.mileage)