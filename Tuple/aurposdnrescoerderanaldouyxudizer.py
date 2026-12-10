student = ("Tahmid", 15, "Computer Science")

print("Student: ", student)
print("Name: ", student[0])
print("Age: ", student[1])
print("Department: ", student[2])

name, age, department = student

print("Unpacked Name: ", name)
print("Unpacked Age: ", age)
print("Unpacked Department: ", department)




students = (
    ("Tahmid", 15, "Computer Science"), 
    ("Molla", 16, "Mathematics"), 
    ("Farzad", 15, "Physics"), 
    ("Muhammad", 16, "Biology")
)

for name, age, department in students:
    name, age, department = student
    print(name, "-", age, "-", department)




student = ("Tahmid", 15, "Computer Science")

print("Fields in a record: ", len(student))
print("Is Tahmid included in the record?: ", "Tahmid" in student)
print("Index of Tahmid: ", student.index("Tahmid"))
print("Number of times 15 apears: ", student.count(15))




student = ("Tahmid", 15, "Computer Science")

student[1] = 16