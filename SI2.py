from SI1 import Company

class Employee(Company):
    def __init__(self, c_name, c_loc, c_type, emp_name, emp_id, emp_salary):
        super().__init__(c_name, c_loc, c_type)
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_salary = emp_salary

    def employee_details(self):
        print("\n--- Employee Details ---")
        print(f"Name : {self.emp_name}")
        print(f"ID : {self.emp_id}")
        print(f"Salary : {self.emp_salary}")
        self.company_details()


# Objects
e1 = Employee("Infosys", "Bangalore", "IT", "Ravi", 101, 45000)
e1.employee_details()
e2 = Employee("Infosys", "Bangalore", "IT", "Manu", 102, 55000)


e2.employee_details()
