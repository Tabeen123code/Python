import math

print("---Math Challenge Lab---")

number = float(input("Enter a number: "))
print("Square Root: ", math.sqrt(number))

base = float(input("Enter the base: "))
power = float(input("Enter the power: "))
print("Result: ", math.pow(base, power))

dec_num = float(input("Enter a decimal number: "))
print("Rounded up: ", math.ceil(dec_num))
print("Rounded down: ", math.floor(dec_num))

radius = float(input("Enter the radius for circle: "))
circumference = 2 * math.pi * radius
print("Circumference: ", circumference)