from hospital import Hospital

class Nurse(Hospital):
    def __init__(self, name, location, nname, shift):
        super().__init__(name, location)
        self.nname = nname
        self.shift = shift

    def show_nurse(self):
        print("I am a Nurse")
        print(f"Nurse Name : {self.nname}")
        print(f"Shift      : {self.shift}")
        self.hosp_details()


obj_n = Nurse("City Hospital", "Bangalore", "Anita", "Night")
obj_n.show_nurse()
