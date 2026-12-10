class Pet:

    game_name = "The Pet game"

    def __init__(self, name, pet_type, age, health=100, energy=100):
        self.name = name
        self.pet_type = pet_type
        self.age = age
        self.health = health
        self.energy = energy

    def show_status(self):
        print("Name:", self.name)
        print("Type:", self.pet_type)
        print("Age:", self.age)
        print("Health:", self.health)
        print("Energy:", self.energy)
        print("Game:", Pet.game_name)

pet1 = Pet("Buddy", "Dog", 3)
pet2 = Pet("Milo", "Cat", 2, 90, 80)
pet3 = Pet("Coco", "Bird", 1, 95, 85)

pet1.show_status()
pet2.show_status()
pet3.show_status()