print("Name: Tahmid")
print("Age: 11")
print("Hobby: Coding")

print("Name:", "Tahmid", "Age:", 11, "Hobby:", "Coding")

print("Hello", end="! ")
print("How are you?")

age = 11
plays_football = True
city = "Dhaka"

print(f"I am {age} years old.")
print(f"I live in {city}.")
print(f"Do I play football? {plays_football}")

import keyword

word = input("Enter a word to check to see if it is a Python Keyword: ")
if keyword.iskeyword(word):
    print(f"'{word}' is a keyword")
else:
    print(f"'{word}' is NOT a keyword.")


birth_year = int(input("Enter your birth year: "))
current_year = 2026
age= current_year - birth_year
print("Your age is ", age)