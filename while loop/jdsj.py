print("When was Napier Bones invented?()")
np_bone = 1617
guess = None

while guess != np_bone:
    guess = int(input("Guess a number between 1000 and 2026: "))
    if guess < np_bone:
        print("Too low. Try again.")
    elif guess > np_bone:
        print("Too high. Try again.")

print("You did it.")