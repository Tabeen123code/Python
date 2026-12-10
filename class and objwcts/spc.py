class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_scores(self, score):
        self.grades.append(score)
        print("Score", score, "added for", self.name)

    def calculate_total(self):
        total = sum(self.grades)
        print("Total score: ", total)

    def calculate_average(self):
        if len(self.grades) == 0:
            print("No value to return")
        else:
            average = sum(self.grades) / len(self.grades)
            print("Current average: ", round(average, 2))

    def show_profile(self):
        print("Name: ", self.name)
        print("Student ID: ", self.student_id)

student1 = Student("Tahmid", "1920")
student1.show_profile()

student1.add_scores(100)
student1.add_scores(99)
student1.add_scores(100)
student1.add_scores(99)
student1.add_scores(98)
student1.add_scores(100)
student1.calculate_total()
student1.calculate_average()