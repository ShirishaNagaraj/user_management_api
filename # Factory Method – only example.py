# Factory Method – only example

class Vehicle:
    def drive(self):
        pass


class Car(Vehicle):
    def drive(self):
        return "Driving Car"


class Bike(Vehicle):
    def drive(self):
        return "Riding Bike"


class VehicleFactory:
    def create_vehicle(self):
        pass


class CarFactory(VehicleFactory):
    def create_vehicle(self):
        return Car()


class BikeFactory(VehicleFactory):
    def create_vehicle(self):
        return Bike()


factory = CarFactory()
vehicle = factory.create_vehicle()
print(vehicle.drive())