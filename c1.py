class Restaurant:
    def __init__(self, r_name, r_loc, r_type):
        self.r_name = r_name
        self.r_loc = r_loc
        self.r_type = r_type

    def restaurant_details(self):
        print("\n--- Restaurant Details ---")
        print(f"Name : {self.r_name}")
        print(f"Location : {self.r_loc}")
        print(f"Type : {self.r_type}")
