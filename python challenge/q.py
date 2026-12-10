score = 0
q1 = input("Who is the best football player in the world? : ")
if q1.lower() == "c.ronaldo":
    score += 1

q2 = input("Which country cheats in every match? : ")
if q2.lower() == "argentina":
    score += 1

q3 = input("WHich country has won the most FIFA World Cups? : ")
if q3.lower() == "brazil":
    score += 1

print("Your score is ", score, "/3")