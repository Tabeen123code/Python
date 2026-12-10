class Character:
    def __init__(self, name, level, health=100):
        self.name = name
        self.level = level
        self.health = health

    def take_damage(self, damage):
        self.health -= damage

        if self.health < 0:
            self.health = 0

        print(self.name, "received ", damage, "damage.")
        print("Remaining Health: ", self.health)

hero = Character("Tahmid", 1000, 1000)

wizard = Character("Reeham", 5, 80)
wizard.take_damage(20)

monster = Character("Shehzad", 3)
monster.take_damage(35)

knight = Character("Mifzal", 10, 150)
knight.take_damage(40)

print("=======Character Information=======\n")

print("\nHero: ")
print("Name:", hero.name)
print("Level: ", hero.level)
print("Health: ", hero.health)

print("\nWizard: ")
print("Name:", wizard.name)
print("Level: ", wizard.level)
print("Health: ", wizard.health)

print("\nMonster: ")
print("Name:", monster.name)
print("Level: ", monster.level)
print("Health: ", monster.health)

print("\nKnight: ")
print("Name:", knight.name)
print("Level: ", knight.level)
print("Health: ", knight.health)