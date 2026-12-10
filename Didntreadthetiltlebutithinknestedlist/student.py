students = {
    "Aman" : {
        "maths" : 94, 
        "science" : 90,
        "english" : 92
    },
    "Tahmid" : {
        "maths" : 100,
        "science" : 100,
        "english" : 98
    },
    "Mifzal" : {
        "maths" : 80,
        "science" : 85,
        "english" : 84
    }
}

print("Aman's Math: ", students["Aman"]["maths"])

students["Aman"]["Math"] = 95

students["Tahmid"]["ICT"] = 100

print("\n===Student Report===")

for name, subjects in students.items():
    print("\nStudent: ", name)

    total = 0

    for subject, score in subject.items():
        print(subject, "-", score)
        total += 1

        average = total/len(subjects)

        if average > highest_average:
            highest_average = average
            highest_name = name

print("\nHighest Student: ", highest_name)
print("Highest Average: ", round(highest_average, 2))