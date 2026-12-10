class Student:

    school = "Codinzy"
    studentnum = 0

    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
        Student.studentnum += 1

student1 = Student("Alice", 10)
student2 = Student("Bob", 11)
student3 = Student("Charlie", 12)

print(student1.name)
print(student2.name)

print("School: ", Student.school)
print("Students:", Student.studentnum)