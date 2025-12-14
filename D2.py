from D1 import Gym

class Member(Gym):
    def __init__(self, g_name, g_loc, trainer_name, m_name, m_age, membership):
        super().__init__(g_name, g_loc, trainer_name)
        self.m_name = m_name
        self.m_age = m_age
        self.membership = membership

    def member_details(self):
        print("\n--- Member Details ---")
        print(f"Name : {self.m_name}")
        print(f"Age : {self.m_age}")
        print(f"Plan : {self.membership}")
        self.gym_details()


# Objects
m1 = Member("FitZone", "Indiranagar", "Vikram", "Abhishek", 22, "6 Months")
m2 = Member("FitZone", "Indiranagar", "Vikram", "Kiran", 25, "1 Year")

m1.member_details()
m2.member_details()
