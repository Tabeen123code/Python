print("Welcome to the pet virtue game.")
pet_name = input("What will you name your pet: ")

hunger = 5
happiness = 5

while True:
    print(f"\n---{pet_name}'s Stats---")
    print(f"Hunger: {hunger}/10")
    print(f"Happiness: {happiness}/10")

    print("What do you want to do.")
    print("1. Feed")
    print("2. Play")
    print("3. Do nothing")
    print("4. Quit")

    choice = input("Enter a number(1-4): ")

    if choice == "1":
        print(f"You fed {pet_name}, YUMMY.")
        hunger += 2
    elif choice == "2":
        print(f"You played with {pet_name}, FUN.")
        happiness += 2
        hunger += 1
    elif choice == "3":
        print(f"{pet_name} stares at you.")
        hunger += 1
        happiness -= 1
    elif choice == "4":
        print(f"Goodbye. {pet_name} will miss you.")
    else:
        print("Invalid Choice. Please try typing a number from 1 to 4.")

    if hunger < 0: hunger = 0
    if happiness > 10: happiness = 10

    if hunger <= 0:
        print(f"O noi. {pet_name} ran away to get snacks. Game Over.")
        break
    if happiness <= 0:
        print(f"O noi. {pet_name} got too sad and ran away. Game Over.")
        break