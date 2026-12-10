class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        print(self.name, "is sleeping")

    def eat(self):
        print(self.name, "is eating")

    def make_sound(self):
        print(self.name, "is making sound")

class Dog(Animal):
    def make_sound(self):
        print(self.name, "says bark.")

class Cat(Animal):
    def make_sound(self):
        print(self.name, "says meow.")

class Bird(Animal):
    def make_sound(self):
        print(self.name, "says chirp")

doggie = Dog("Michael")
catty = Cat("Denni")
birded = Bird("Oliviera")

doggie.make_sound()
doggie.sleep()
doggie.eat()

catty.make_sound()
catty.sleep()

birded.make_sound()
birded.eat()