class Gym:
    def __init__(self, g_name, g_loc, trainer_name):
        self.g_name = g_name
        self.g_loc = g_loc
        self.trainer_name = trainer_name

    def gym_details(self):
        print("\n--- Gym Details ---")
        print(f"Gym : {self.g_name}")
        print(f"Location : {self.g_loc}")
        print(f"Trainer : {self.trainer_name}")
