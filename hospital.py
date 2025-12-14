class Hospital:
    def __init__(self, name, location):
        self.name = name
        self.location = location

    def hosp_details(self):
        print("I am a Hospital")
        print(f"Hospital Name : {self.name}")
        print(f"Location      : {self.location}")
