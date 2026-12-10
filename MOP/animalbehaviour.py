class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.namer, "makes a sound.")

    def info(self):
        print(self.name, "is an animal.")

class Dog(Animal):
    def speak(self):
        print(self.name, "says woof.")

class Cat(Animal):
    def speak(self):
        print(self.name, "says meow.")

class Cow(Animal):
    def speak(self):
        print(self.name, "says moo.")

dog = Dog("Jacob")
cat = Cat("Sugar")
cow = Cow("Buffalo")

dog.speak()
dog.info()

cat.speak()
cat.info()

cow.speak()
cow.info()