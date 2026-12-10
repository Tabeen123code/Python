class Student:

    school_name = "XYZ schooling"

    def __init__(self, name, grade, club="No club"):
        self.name = name
        self.grade = grade
        self.club = club

    def show_records(self):
        print("==--==--== Student Records ==--==--\n")
        print("Name:", self.name)
        print("Grade:", self.grade)
        print("Club:", self.club)
        print("School Name: ", Student.school_name)

    def promote(self):
        self.grade += 1
        print(self.name, "has been promoted to grade", self.grade)

    def join_club(self, new_club):
        self.club = new_club
        print(self.name, "has joined the", self.club, "club.")
    
student1 = Student("Tahmid", 5, "Coding club")
student2 = Student("Reeham", 5)
student3 = Student("Shehzad", 4, "Science club")

student1.show_records()
student2.show_records()
student3.show_records()

student1.promote()
student3.join_club("Sports club")

print("--==--==--SCHOOL NAME UPDATED--==--==\n")

Student.school_name = "MNO schooling"

student1.show_records()
student2.show_records()
student3.show_records()