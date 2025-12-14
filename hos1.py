from hospital import Hospital

class Doctor(Hospital):
    def __init__(self, name, location, dname, speciality):
        super().__init__(name, location)
        self.dname = dname
        self.speciality = speciality

    def show_doctor(self):
        print("I am a Doctor")
        print(f"Doctor Name  : {self.dname}")
        print(f"Speciality   : {self.speciality}")
        self.hosp_details()



obj_d = Doctor("City Hospital", "Bangalore", "Dr. Kumar", "Cardiology")
obj_d.show_doctor()
