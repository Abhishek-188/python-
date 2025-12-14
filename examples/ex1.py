class school:
    def __init__(self, s_name,s_location,s_medium):
        self.s_name=s_name
        self.s_location=s_location
        self.s_medium=s_medium
        
    def school_details(self):
        print(f"school name:{self.s_name}")
        print(f"school location:{self.s_location}")
        print(f"school medium:{self.s_medium}")
        