from c1 import Restaurant

class Food(Restaurant):
    def __init__(self, r_name, r_loc, r_type, food_name, price, category):
        super().__init__(r_name, r_loc, r_type)
        self.food_name = food_name
        self.price = price
        self.category = category

    def food_details(self):
        print("\n--- Food Details ---")
        print(f"Food : {self.food_name}")
        print(f"Price : {self.price}")
        print(f"Category : {self.category}")
        self.restaurant_details()


f1 = Food("SpiceHub", "Koramangala", "Veg", "Paneer Butter Masala", 180, "Main Course")
f2 = Food("SpiceHub", "Koramangala", "Veg", "Gobi Manchurian", 120, "Starter")

f1.food_details()
f2.food_details()
