class UserProfile:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

user1 = UserProfile("Tahmid", 11, "Dhaka")
user2 = UserProfile("Rahim", 12, "Chittagong")

print(user1.name)
print(user2.name)