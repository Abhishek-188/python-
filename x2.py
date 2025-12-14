from x1 import Vehicle

class Car(Vehicle):
    def __init__(self, brand, wheel, color, model, fuel, mileage):
        super().__init__(brand, wheel, color)
        self.model = model
        self.fuel = fuel
        self.mileage = mileage

    def car_details(self):
        print("\n--- Car Details ---")
        print(f"Model : {self.model}")
        print(f"Fuel  : {self.fuel}")
        print(f"Mileage : {self.mileage}")
        self.vehicle_details()


class ElectricCar(Car):
    def __init__(self, brand, wheel, color, model, fuel, mileage, battery, range_km, charging_time):
        super().__init__(brand, wheel, color, model, fuel, mileage)
        self.battery = battery
        self.range_km = range_km
        self.charging_time = charging_time

    def electric_details(self):
        print("\n--- Electric Car Details ---")
        print(f"Battery : {self.battery}")
        print(f"Range : {self.range_km} KM")
        print(f"Charging Time : {self.charging_time}")
        self.car_details()


# OBJECTS
e1 = ElectricCar("Tata", 4, "Blue", "Nexon EV", "Electric", "0", "40 kWh", 320, "50 min")
e1.electric_details()
