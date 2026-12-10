num = 55
guess = None

while guess != num:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < num:
        print("Too low. Try again.")
    elif guess > num:
        print("Too high. Try again.")

print("You did it.")