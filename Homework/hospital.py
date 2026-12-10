patients = ["Jay", "Alif", "Sara"]

print("Current patients: ", patients)

patients.append("Maria")

served = patients.pop(0)

print("Patient served: ", served)

treatment_stack = []

treatment_stack.append("Alif - Fever treatment")
treatment_stack.append("Sara - Headache treatment")
treatment_stack.append("Maria - Cold treatment")

print("Treatment Records:", treatment_stack)

removed = treatment_stack.pop()

print("Undo treatment:", removed)
print("Updated treatment records:", treatment_stack)

print("Remaining patients:", patients)
print("Total patients waiting:", len(patients))
print("All treatment records:", treatment_stack)