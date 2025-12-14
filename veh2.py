from vehicle import Vehicle

class Cycle(Vehicle):
    def __init__(self, brand, model, color, gear_count):
        super().__init__(brand, model, color)
        self.gear_count = gear_count

    def show_cycle(self):
        print("I am a Cycle")
        print(f"Gears : {self.gear_count}")
        self.show_details()


# Object Creation
obj_cycle = Cycle("Hero", "Ranger", "Red", 6)
obj_cycle.show_cycle()
