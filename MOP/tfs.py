class Transport():
    def calculate_fare(self, distance):
        return 0

class Bus(Transport):
    def calculate_fare(self, distance):
        return distance * 2

class Taxi(Transport):
    def calculate_fare(self, distance):
        return distance * 10

class BikeTaxi(Transport):
    def calculate_fare(self, distance):
        return distance * 6

transport_options = [
    Bus(), 
    Taxi(), 
    BikeTaxi()
]

distance = 10

for transport in transport_options:
    print("Fare: ", transport.calculate_fare(distance))