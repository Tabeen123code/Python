def calculate_score(points, bonus):

    final_score = points + bonus

    return final_score

points = int(input("Enter your points: "))
bonus = int(input("Enter your bonus points: "))

score = calculate_score(points, bonus)

print("Final Score: ", score)