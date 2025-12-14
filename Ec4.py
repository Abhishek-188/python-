class Car:
    showroom = "AutoHub"

    def __init__(self, model):
        self.model = model

    def info(self):
        print(self.model, Car.showroom)


c1 = Car("City")
c1.info()
