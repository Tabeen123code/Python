for num in range(1, 11):
    if num == 7:
        break
    if num % 2 == 0:
        continue
    if num == 5:
        pass
    print(num)