from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def move(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car engine started.")

    def move(self):
        print("Car is driving on the road")

    def stop(self):
        print("Car braked and stopped")

class Bike(Vehicle):
    def start(self):
        print("Bike started moving.")
    
    def move(self):
        print("Bike is riding")
    
    def stop(self):
        print("Bike stopped")

class ElectricCar(Vehicle):
    def start(self):
        print("Electric Car started with no sound")
    
    def move(self):
        print("Electric Car is Driving")
    
    def stop(self):
        print("Electic Car stopped with its automatic brake system")

vehicles = [
    Car(), 
    Bike(), 
    ElectricCar()
]

for vehicle in vehicles:
    vehicle.start()
    vehicle.move()
    vehicle.stop()
    print()