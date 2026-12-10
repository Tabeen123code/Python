password = input("Enter your password: ")
upper_count = 0

for char in password:
    if char.isupper():
        upper_count += 1

print(f"Your password has {upper_count} uppercase letters.")