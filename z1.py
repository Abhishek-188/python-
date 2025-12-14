class Animal:
    def __init__(self, species, sound, food):
        self.species = species
        self.sound = sound
        self.food = food

    def animal_info(self):
        print("\n--- Animal Info ---")
        print(f"Species : {self.species}")
        print(f"Sound   : {self.sound}")
        print(f"Food    : {self.food}")
