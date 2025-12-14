class Laptop:
    brand = "Tech"

    def __init__(self, series):
        self.series = series

    def details(self):
        print(self.series, Laptop.brand)


l1 = Laptop("Pro10")
l1.details()
