class Company:
    def __init__(self, c_name, c_loc, c_type):
        self.c_name = c_name
        self.c_loc = c_loc
        self.c_type = c_type

    def company_details(self):
        print("\n--- Company Details ---")
        print(f"Company Name : {self.c_name}")
        print(f"Location     : {self.c_loc}")
        print(f"Type         : {self.c_type}")
