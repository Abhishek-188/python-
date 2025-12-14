class Vehicle:
    def __init__(self, brand, wheel, color):
        self.brand = brand
        self.wheel = wheel
        self.color = color

    def vehicle_details(self):
        print("\n--- Vehicle Details ---")
        print(f"Brand : {self.brand}")
        print(f"Wheels : {self.wheel}")
        print(f"Color : {self.color}")
