class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year =  year
        self.is_driving = False

    def show_detaila(self):
        print(f"Cars details: {self.year}, {self.model}, {self.brand}")

    def start_engine(self):
        print("Engine started")
        self.is_driving = True

    def drive(self):
        if self.is_driving == True:
            print("The car is now driving")
        else:
            print("Start the car before driving")

my_car = Car("Toyota", "Camron", 2015)
my_car2 = Car("Honda", "Civic", 2020)
my_car3 = Car("McLaren", "SU26V", 2026)

print("Car 1: ")
my_car.show_detaila()
my_car.start_engine()
my_car.drive()

print("Car 2:")
my_car2.show_detaila()
my_car2.start_engine()
my_car2.drive()

print("Car 3:")
my_car3.show_detaila()
my_car3.drive()