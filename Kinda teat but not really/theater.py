row = int(input("Enter number of rows: "))
seats = int(input("Enter number of seats per row: "))

# Outer row controls the rows
for row in range(1, row + 1):

    # Inner loop controls the seats
    for seat in range(1, seats + 1):
        print("R", str(row) + "-5" + str(seat), end=" | ")
    print()