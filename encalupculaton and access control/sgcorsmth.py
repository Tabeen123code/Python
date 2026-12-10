class Student:
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if 0 < new_grade < 100:
            self.__grade = new_grade
            print("Grade updated successfully.")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")

    def show_info(self):
        print("Name: ", self.name)
        print("Grade: ", self.__grade)

student = Student("Nahwan", 98)
print("Current grade: ", student.get_grade())
student.set_grade(99)
print("New grade: ", student.get_grade())
student.set_grade(1000)
student.set_grade(-109)
print(student.__grade)