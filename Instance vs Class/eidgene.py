class Employee:
    company = "TechnoSoft"
    next_id = 1

    def __init__(self, name, department):
        self.name = name
        self.department = department

        self.employee_id = f"EMP{Employee.next_id:03d}"

        Employee.next_id += 1

emp1 = Employee("John Doe", "Engineering")
emp2 = Employee("Tahmid Khan", "IT")
emp3 = Employee("Jane Smith", "Marketing")

print(emp1.employee_id)
print(emp2.employee_id)
print(emp3.employee_id)

print(emp1.company)