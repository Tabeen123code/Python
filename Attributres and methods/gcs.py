class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.level = 1
        self.score = 0

    def attack(self):
        self.level += 10
        print(self.name, "attacked")

    def heal(self):
        self.health +=20

        if self.health > 100:
            self.health = 100

        print(self.name, "healed.")

    def levelup(self):
        self.level +=1
        print(self.name, "leveled up to level", self.level)

    def show_status(self):
        print("Name: ", self.name)
        print("Health: ", self.health)
        print("Level: ", self.level)
        print("Score: ", self.score)

player = Player("Tahmid")

player.attack()
player.attack()
player.heal()
player.heal()
player.attack()
player.levelup()

player.show_status()