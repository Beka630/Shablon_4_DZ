from abc import ABC, abstractmethod


class IVehicle(ABC):

    @abstractmethod
    def drive(self):
        pass

    @abstractmethod
    def refuel(self):
        pass


class Car(IVehicle):
    def __init__(self, brand, model, fuel_type):
        self.brand = brand
        self.model = model
        self.fuel_type = fuel_type

    def drive(self):
        print(f"Car {self.brand} {self.model} is driving.")

    def refuel(self):
        print(f"Car refueled with {self.fuel_type}.")


class Motorcycle(IVehicle):
    def __init__(self, moto_type, engine_volume):
        self.moto_type = moto_type
        self.engine_volume = engine_volume

    def drive(self):
        print(f"{self.moto_type} motorcycle ({self.engine_volume}cc) is driving.")

    def refuel(self):
        print("Motorcycle refueled.")


class Truck(IVehicle):
    def __init__(self, load_capacity, axles):
        self.load_capacity = load_capacity
        self.axles = axles

    def drive(self):
        print(f"Truck with {self.load_capacity} tons capacity is driving.")

    def refuel(self):
        print("Truck refueled.")


class Bus(IVehicle):
    def __init__(self, passenger_capacity):
        self.passenger_capacity = passenger_capacity

    def drive(self):
        print(f"Bus with {self.passenger_capacity} passengers is driving.")

    def refuel(self):
        print("Bus refueled.")


class VehicleFactory(ABC):

    @abstractmethod
    def create_vehicle(self):
        pass


class CarFactory(VehicleFactory):
    def __init__(self, brand, model, fuel_type):
        self.brand = brand
        self.model = model
        self.fuel_type = fuel_type

    def create_vehicle(self):
        return Car(self.brand, self.model, self.fuel_type)


class MotorcycleFactory(VehicleFactory):
    def __init__(self, moto_type, engine_volume):
        self.moto_type = moto_type
        self.engine_volume = engine_volume

    def create_vehicle(self):
        return Motorcycle(self.moto_type, self.engine_volume)


class TruckFactory(VehicleFactory):
    def __init__(self, load_capacity, axles):
        self.load_capacity = load_capacity
        self.axles = axles

    def create_vehicle(self):
        return Truck(self.load_capacity, self.axles)


class BusFactory(VehicleFactory):
    def __init__(self, passenger_capacity):
        self.passenger_capacity = passenger_capacity

    def create_vehicle(self):
        return Bus(self.passenger_capacity)


def main():
    print("Choose vehicle type: car / motorcycle / truck / bus")
    choice = input("Enter type: ").lower()

    factory = None

    if choice == "car":
        brand = input("Enter brand: ")
        model = input("Enter model: ")
        fuel = input("Enter fuel type: ")
        factory = CarFactory(brand, model, fuel)

    elif choice == "motorcycle":
        moto_type = input("Enter motorcycle type: ")
        engine_volume = int(input("Enter engine volume (cc): "))
        factory = MotorcycleFactory(moto_type, engine_volume)

    elif choice == "truck":
        load_capacity = float(input("Enter load capacity (tons): "))
        axles = int(input("Enter number of axles: "))
        factory = TruckFactory(load_capacity, axles)

    elif choice == "bus":
        passenger_capacity = int(input("Enter passenger capacity: "))
        factory = BusFactory(passenger_capacity)

    else:
        print("Invalid vehicle type!")
        return

    vehicle = factory.create_vehicle()
    vehicle.drive()
    vehicle.refuel()


if __name__ == "__main__":
    main()