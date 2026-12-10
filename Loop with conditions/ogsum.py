numbers = [123, 765, 908]

for number in numbers:
    temp = number
    digit_sum = 0

    while temp >0:
        digit = temp % 10
        digit_sum += digit
        temp //= 10

    print(numbers, "-> Digit sum:", digit_sum)