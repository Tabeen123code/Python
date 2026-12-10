print("===Student Record===\n")

students = (
    ("Tahmid", 15, "Computer Science"), 
    ("Molla", 16, "Mathematics"), 
    ("Muhammad", 15, "Biology"), 
    ("Farzad", 16, "Physics")
)

for name, age, department in students:
    print(f"{name} - {age} - {department}")

sample_record = students[0]
print(f"\nTotal fields in each record: len(sample_record)")
target_name = "Tahmid"
found_name = any(target_name in s for s in students)
print("Is Tahmid in the records: ", found_name)

print("Position of Tahmid: ", sample_record.index("Tahmid"))

age_count = sum(1 for s in students if s[1] == 15)
print("Number of students aged 15: ", age_count)