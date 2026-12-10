class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hi, I am", self.name)

class Student(Person):
    def introduce(self):
        print("I am ", self.name, "and I am a student.")

class Teacher(Person):
    def introduce(self):
        print("I am ", self.name, "and I am a teacher.")

class Coach(Person):
    def introduce(self):
        print("I am", self.name, "and I am a coach.")

student = Student("Tommy")
teacher = Teacher("Miss Hargunaverdy")
coach = Coach("Sir Burgundy")

student.introduce()
teacher.introduce()
coach.introduce()