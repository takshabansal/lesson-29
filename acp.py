class Vehicle:
    def __init__(self, fare):
        self.fare = fare
    def total_fare(self):
        return self.fare
class Bus(Vehicle):
    def __init__(self, fare, passengers):
        super().__init__(fare)
        self.passengers = passengers
    def total_bus_fare(self):
        base_fare = self.passengers * self.fare
        maintenance_charge = 0.10 * base_fare   # 10% extra charge
        return base_fare + maintenance_charge
fare_per_person = float(input("Enter fare per person: "))
num_passengers = int(input("Enter number of passengers: "))
bus = Bus(fare_per_person, num_passengers)
print("Total Bus Fare:", bus.total_bus_fare())