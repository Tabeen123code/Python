class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(self.name, "is doing general work.")

    def report(self):
        print(self.name, "submitted a report.")

class Manager(Employee):
    def work(self):
        print(self.name, "is leading the team.")

class Developer(Employee):
    def work(self):
        print(self.name, "is writing a code.")

class Designer(Employee):
    def work(self):
        print(self.name, "is designing the interface.")

staff = [
    Manager("Alice"), 
    Developer("Tahmid"), 
    Designer("Anthony")
]

print("=====--===== WORKDAY =====--=====")

for employee in staff:
    employee.work()
    employee.report()