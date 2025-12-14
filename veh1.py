from vehicle import Vehicle

class Car(Vehicle):
    def __init__(self, brand, model, color, fuel):
        super().__init__(brand, model, color)
        self.fuel = fuel

    def show_car(self):
        print("I am a Car")
        print(f"Fuel Type : {self.fuel}")
        self.show_details()


# Object Creation
obj_car = Car("Honda", "City", "White", "Petrol")
obj_car.show_car()
