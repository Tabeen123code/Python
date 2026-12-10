
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def move(self):
        print(self.brand, "is moving")

    def stop(self):
        print(self.brand, "has stopped")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def move(self):
        print(self.brand, self.model, "is driving")

    def honk(self):
        print("Beep beep!")


class Bike(Vehicle):
    def move(self):
        print(self.brand, "bike is riding")

    def kickstand(self):
        print("Kickstand is down")


class ElectricCar(Car):
    def charge(self):
        print(self.brand, "is charging")


car = Car("Toyota", "Corolla")
bike = Bike("Yamaha")
electric = ElectricCar("Tesla", "Model 3")

car.move()
car.honk()
car.stop()

bike.move()
bike.kickstand()
bike.stop()

electric.move()
electric.honk()
electric.charge()
electric.stop()