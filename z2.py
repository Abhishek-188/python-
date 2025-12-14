from z1 import Animal

class Pet(Animal):
    def __init__(self, species, sound, food, pet_name, owner, mood):
        super().__init__(species, sound, food)
        self.pet_name = pet_name
        self.owner = owner
        self.mood = mood

    def pet_info(self):
        print("\n--- Pet Info ---")
        print(f"Pet Name : {self.pet_name}")
        print(f"Owner    : {self.owner}")
        print(f"Mood     : {self.mood}")
        self.animal_info()


class CelebrityPet(Pet):
    def __init__(self, species, sound, food, pet_name, owner, mood, followers, brand_deal, talent):
        super().__init__(species, sound, food, pet_name, owner, mood)
        self.followers = followers
        self.brand_deal = brand_deal
        self.talent = talent

    def celeb_info(self):
        print("\n--- Celebrity Pet Info ---")
        print(f"Followers : {self.followers}")
        print(f"Brand Deal: {self.brand_deal}")
        print(f"Talent    : {self.talent}")
        self.pet_info()



cp1 = CelebrityPet(
    "Cat",
    "Meowww 😼",
    "Fish & Attitude",
    "Mr. Whiskers",
    "Abhishek",
    "Moody but cute",
    1200000,
    "Pet Fashion Pawtners",
    "Screaming at 3AM for no reason"
)

cp1.celeb_info()
