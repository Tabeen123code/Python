import calculator_pi

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition: ", calculator_pi.add(num1, num2))
print("Subtract: ", calculator_pi.subtarct(num1, num2))
print("Multiply: ", calculator_pi.multiply(num1, num2))
print("Divide: ", calculator_pi.divide(num1, num2))

from calculator_pi import add, multiply
print("Direct add:(3+4) ", add(3, 4))
print("Direct multiply:(6*7) ", multiply(6, 7))