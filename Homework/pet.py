
class Pet:
    def __init__(self, name):
        self.name = name
        self.feed = 50
        self.play = 50
        self.sleep = 50

    def feed_pet(self):
        self.feed += 10
        if self.feed > 100:
            self.feed = 100
        print(self.name, "is fed.")

    def play_pet(self):
        self.play += 10
        if self.play > 100:
            self.play = 100
        print(self.name, "is playing.")

    def sleep_pet(self):
        self.sleep += 10
        if self.sleep > 100:
            self.sleep = 100
        print(self.name, "is sleeping.")

    def train(self):
        self.feed -= 7
        self.sleep -= 5
        self.play += 5
        print(self.name, "is training.")

    def show_status(self):
        print("Name: ", self.name)
        print("Feed: ", self.feed)
        print("Play: ", self.play)
        print("Sleep: ", self.sleep)


pet = Pet("Joey")

print("Before status:")
pet.show_status()

pet.feed_pet()
pet.play_pet()
pet.sleep_pet()
pet.feed_pet()
pet.train()
pet.sleep_pet()

print("After status:")
pet.show_status()