class Product:
    def __init__(self, brand, origin, warranty):
        self.brand = brand
        self.origin = origin
        self.warranty = warranty

    def product_details(self):
        print("\n--- Product Details ---")
        print(f"Brand : {self.brand}")
        print(f"Origin : {self.origin}")
        print(f"Warranty : {self.warranty}")