from ex1 import school

class student:
    def __init__(self,s_name,s_location,s_medium,st_name,s_age,s_mobno):
        self.st_name=st_name
        self.s_location=s_location
        self.s_medium=s_medium
        self.s_name=s_name
        self.s_age=s_age
        self.s_mobno=s_mobno
        
    def student_details(self):
        print("student deatis")
        print(f"school name:{self.st_name}")
        print(f"school location:{self.s_location}")
        print(f"school medium:{self.s_medium}")
        print(f"student name:{self.s_name}")
        print(f"student age:{self.s_age}")
        print(f"student mobno:{self.s_mobno}")
        
    
obj_s=student("gh","Bnglr","english","Abhi",25,7019016709)
obj_s.student_details()
