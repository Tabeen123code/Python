class Student:
    school_name = "Greenfield High School"
    student_count = 0

    def __init__(self, name, grade, section):
        self.name = name
        self.grade = grade
        self.section = section
        Student.student_count += 1

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Grade: {self.grade}")
        print(f"Section: {self.section}")
        print(f"School: {Student.school_name}")
        print()


student1 = Student("Alice", 10, "A")
student2 = Student("Bob", 10, "B")
student3 = Student("Charlie", 9, "A")
student4 = Student("Diana", 9, "B")
student5 = Student("Ethan", 8, "A")

print("=== Student Information ===")
student1.display_info()
student2.display_info()
student3.display_info()
student4.display_info()
student5.display_info()

print("Total students:", Student.student_count)

print("\n=== Changing School Name Through Class ===")
Student.school_name = "Sunrise International School"

student1.display_info()
student2.display_info()
student3.display_info()

print("=== Demonstrating Shadowing Trap ===")

student1.school_name = "Private Academy"

print("Student 1 school:", student1.school_name)
print("Student 2 school:", student2.school_name)
print("Student 3 school:", student3.school_name)
print("Class school name:", Student.school_name)