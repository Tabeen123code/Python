while True:
    password = input("Enter a password: ")

    if len(password) < 8:
        print("Password too short. Must be 8 characters or more.")
        continue
    if not any(c.isupper() for c in password):
        print("Password must contain atleast 1 upper letter.")
        continue
    if not any(c.isdigit() for c in password):
        print("Password must contain atleast 1 number.")
        continue

    print("Strong password.")
    break