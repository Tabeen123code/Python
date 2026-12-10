score = 0

def addpoints(points):
    global score

    score = score + points

    print("Points added: ", points)
    print("Current Score: ", score)


def losepoints(points):
    global score

    score = score - points
    print("Points lost: ", points)
    print("Current Score: ", score)


earn = int(input("Enter how many points you have earned: "))
lose = int(input("Enter how many points you have lost: "))

addpoints(earn)
losepoints(lose)

print("Final Score: ", score)