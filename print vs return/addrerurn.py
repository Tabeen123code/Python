def add(a, b):
    return a + b

result = add(5, 3)
print(result)
print(result + 100)
print(result * result)


def max_of_three(a, b, c):
    if a >= b and a >=c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

result = max_of_three(12, 45, 30)
print("The maximum number: ", result)


def if_leap(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False

year = 7896
print("Leap Year: ", if_leap(year))


def reverse_number(n):
    rev = 0
    while n > 0:
        digital = n % 10
        rev = rev * 10 + digital
        n = n//10
    return rev

print("Reversed: ", reverse_number(1234))