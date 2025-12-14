from u1 import Hospital

class Patient(Hospital):
    def __init__(self, h_name, h_loc, h_type, p_name, p_age, disease):
        super().__init__(h_name, h_loc, h_type)
        self.p_name = p_name
        self.p_age = p_age
        self.disease = disease

    def patient_details(self):
        print("\n--- Patient Details ---")
        print(f"Name : {self.p_name}")
        print(f"Age : {self.p_age}")
        print(f"Disease : {self.disease}")
        self.hospital_details()


class InPatient(Patient):
    def __init__(self, h_name, h_loc, h_type, p_name, p_age, disease, room_no, days, bill):
        super().__init__(h_name, h_loc, h_type, p_name, p_age, disease)
        self.room_no = room_no
        self.days = days
        self.bill = bill

    def inpatient_details(self):
        print("\n--- In-Patient Details ---")
        print(f"Room No : {self.room_no}")
        print(f"Days Admitted : {self.days}")
        print(f"Bill Amount : {self.bill}")
        self.patient_details()


# OBJECT
ip1 = InPatient("Apollo", "Jayanagar", "Multi-Speciality", "Keerthi", 30, "Fever", 204, 3, 15000)
ip1.inpatient_details()
