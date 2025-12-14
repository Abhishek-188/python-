class Vehicle:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def show_details(self):
        print("I am a Vehicle")
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
        print(f"Color : {self.color}")
