start_day = 2
totday = 30
column = 0

for i in range(start_day):
    print("   ", end=" ")
    column += 1

for day in range(1, totday + 1):
    print(f"{day:3}", end=" ")

    column += 1

    if column == 7:
        print()
        column = 0