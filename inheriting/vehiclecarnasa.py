class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def move(self):
        print(self.brand, "is moving")

class Car(Vehicle):
    def __init__(self, brand, wheels):
        super().__init__(brand)
        self.wheels = wheels

    def honk(self):
        print("Beep Beep")

class Electrnic(Car):
    def __init__(self, brand, wheels, battery):
        super().__init__(brand, wheels)
        self.battery = battery

    def charge(self):
        print(self.brand, "is charging")

car = Electrnic("CyberTruck", 6, 89)

car.move()
car.honk()
car.charge()