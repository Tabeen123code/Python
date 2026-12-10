import grade_q

marks = float(input("Enter your marks: "))
grade = grade_q.calculate_grade(marks)
result = grade_q.check_pass(marks)

print("Marks: ", marks)
print("Grade: ", grade)
print("Result: ", result)

students = {
    "Shayaan": 85,
    "Tahmid": 100,
    "Mifzal": 21
}

print("\n Class Report")
for name, students_marks in students.items():
    student_grade = grade_q.calculate_grade(students_marks)
    print(name, "-", student_grade)