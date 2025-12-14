
from B1 import Product

class Mobile(Product):
    def __init__(self, brand, origin, warranty, model, ram, storage):
        super().__init__(brand, origin, warranty)
        self.model = model
        self.ram = ram
        self.storage = storage

    def mobile_details(self):
        print("\n--- Mobile Details ---")
        print(f"Model : {self.model}")
        print(f"RAM : {self.ram}")
        print(f"Storage : {self.storage}")
        self.product_details()



m1 = Mobile("Samsung", "India", "1 Year", "A52", "8GB", "128GB")
m2 = Mobile("Apple", "USA", "1 Year", "iPhone 14", "6GB", "128GB")

m1.mobile_details()
m2.mobile_details()
