import random
import math

secret = random.randint(1, 15)
square = secret ** 2

print("Find the square root of ", square)

guess = int(input("You gyess: "))
carrect_ans = math.sqrt(square)

if guess == carrect_ans:
    print("Correct.")
else:
    print("Wrong")
    print("The correct answer is ", int(carrect_ans))