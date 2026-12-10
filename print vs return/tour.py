def get_result(our_points, opp_points):

    if our_points > opp_points:
        return "I win!!!!!!!!!!!!!!"
    elif opp_points > our_points:
        return " I lose :( :( :( :( :( :( :("
    else:
        return "It's a tie.................."

our_points = int(input("Enter your points: "))
opp_points = int(input("Enter opponent points: "))

result = get_result(our_points, opp_points)

print("Tournament Result: ", result)