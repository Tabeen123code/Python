# Hallow square designer
size = 9

# Outer loop controls the rows
for row in range(size):
    # Inner loop controls the columns
    for col in range(size):
        # Print star on the border
        if row == 0 or row == size - 1 or col == 0 or col == size - 1:
            print("*", end="")
        # Print space inside the square
        else:
            print(" ", end="")
    # Move to the next row
    print()