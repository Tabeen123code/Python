def add(a, b):
    return a + b


def substract(a, b):
    return a - b


def multiply(a, b):
    return a * b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition: ", add(num1, num2))
print("Substraction: ", substract(num1, num2))
print("Multiplication: ", multiply(num1, num2))