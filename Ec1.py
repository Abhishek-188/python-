class Employee:
    Company = "Infosys"
    Company_loc = "Bangalore"

    def __init__(self, e_name, e_id, e_age, salary, dept):
        self.e_name = e_name
        self.e_id = e_id
        self.e_age = e_age
        self.salary = salary
        self.dept = dept

    def emp_details(self):
        print("\n--- Employee Details ---")
        print(f"Name   : {self.e_name}")
        print(f"Emp ID : {self.e_id}")
        print(f"Age    : {self.e_age}")
        print(f"Salary : {self.salary}")
        print(f"Dept   : {self.dept}")
        print(f"Company: {Employee.Company}")


e1 = Employee("Abhishek", 101, 20, 25000, "DevOps")
e1.emp_details()

e2 = Employee("Arun", 102, 22, 32000, "HR")
e2.emp_details()
