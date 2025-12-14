class Mobile:
    brand_name = "iPhone"
    origin = "India"

    def __init__(self, model, ram, storage, price):
        self.model = model
        self.ram = ram
        self.storage = storage
        self.price = price

    def mobile_details(self):
        print("\n--- Mobile Details ---")
        print(f"Model   : {self.model}")
        print(f"RAM     : {self.ram}")
        print(f"Storage : {self.storage}")
        print(f"Price   : {self.price}")
        print(f"Brand   : {Mobile.brand_name}")


m1 = Mobile("iPhone 25", "6GB", "128GB", 150000)
m1.mobile_details()

m2 = Mobile("Samsung S20", "8GB", "256GB", 300000)
m2.mobile_details()
