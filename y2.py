from y1 import Company

class Employee(Company):
    def __init__(self, c_name, c_loc, c_type, e_name, e_id, e_salary):
        super().__init__(c_name, c_loc, c_type)
        self.e_name = e_name
        self.e_id = e_id
        self.e_salary = e_salary

    def employee_details(self):
        print("\n--- Employee Details ---")
        print(f"Name : {self.e_name}")
        print(f"ID : {self.e_id}")
        print(f"Salary : {self.e_salary}")
        self.company_details()


class Manager(Employee):
    def __init__(self, c_name, c_loc, c_type, e_name, e_id, e_salary, dept, team_size, grade):
        super().__init__(c_name, c_loc, c_type, e_name, e_id, e_salary)
        self.dept = dept
        self.team_size = team_size
        self.grade = grade

    def manager_details(self):
        print("\n--- Manager Details ---")
        print(f"Department : {self.dept}")
        print(f"Team Size  : {self.team_size}")
        print(f"Grade      : {self.grade}")
        self.employee_details()



m1 = Manager("Infosys", "Bangalore", "IT", "Arjun", 2001, 60000, "Development", 10, "Level 2")
m1.manager_details()
