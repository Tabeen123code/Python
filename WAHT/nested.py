# Number of rows in triangle
rows = 5

# Outer loop controls the number of rows
for row in range(1, rows + 1):

    # Inner loop controls stars on the current row
    for star in range(row):
        print("*", end="")

    # Move to the next line after each row
    print()