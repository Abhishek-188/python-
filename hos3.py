from hospital import Hospital

class Patient(Hospital):
    def __init__(self, name, location, pname, disease):
        super().__init__(name, location)
        self.pname = pname
        self.disease = disease

    def show_patient(self):
        print("I am a Patient")
        print(f"Patient Name : {self.pname}")
        print(f"Disease      : {self.disease}")
        self.hosp_details()


obj_p = Patient("City Hospital", "Bangalore", "Ravi", "Fever")
obj_p.show_patient()
