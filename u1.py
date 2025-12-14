class Hospital:
    def __init__(self, h_name, h_loc, h_type):
        self.h_name = h_name
        self.h_loc = h_loc
        self.h_type = h_type

    def hospital_details(self):
        print("\n--- Hospital Details ---")
        print(f"Name : {self.h_name}")
        print(f"Location : {self.h_loc}")
        print(f"Type : {self.h_type}")
