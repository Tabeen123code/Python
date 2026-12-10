rows = 100

# Outer loop controls the rows
for row in range(1, rows + 1):

    # Print spaces before the numbers
    print("" * (rows-row), end="")

    # Print numbers from 1 up to the current row
    for number in range(1, row + 1):
        print(number, end="")

    # Move to the next line
    print()