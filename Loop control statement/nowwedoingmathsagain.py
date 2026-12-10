print("Numbers 1 to 10, skipping multiples of 3: ")
for num in range(1, 11):
    if num % 3 == 0:
        continue
    print(num, end=" ")