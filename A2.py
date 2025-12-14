from A1 import Hospital

class Patient(Hospital):
    def __init__(self, h_name, h_loc, h_type, p_name, p_age, p_disease):
        super().__init__(h_name, h_loc, h_type)
        self.p_name = p_name
        self.p_age = p_age
        self.p_disease = p_disease

    def patient_details(self):
        print("\n--- Patient Details ---")
        print(f"Name : {self.p_name}")
        print(f"Age : {self.p_age}")
        print(f"Disease : {self.p_disease}")
        self.hospital_details()


p1 = Patient("Apollo", "Jayanagar", "Multi-Speciality", "Arjun", 26, "Fever")
p2 = Patient("Apollo", "Jayanagar", "Multi-Speciality", "Kavya", 33, "Diabetes")

p1.patient_details()
p2.patient_details()
