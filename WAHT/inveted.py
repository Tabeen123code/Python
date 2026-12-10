# Inverted number pattern
rows = 100

for rows in range(rows, 0, -1):
    for num in range(1, rows + 1):
        print(num, end=" ")
    print()