from vehicle import Vehicle

class Bus(Vehicle):
    def __init__(self, brand, model, color, capacity):
        super().__init__(brand, model, color)
        self.capacity = capacity

    def show_bus(self):
        print("I am a Bus")
        print(f"Capacity : {self.capacity} seats")
        self.show_details()


# Object Creation
obj_bus = Bus("Tata", "Starbus", "Yellow", 50)
obj_bus.show_bus()
