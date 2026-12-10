def add_numbers(a, b):
    result = a + b
    print("Sum: ", result)

def multiply_numbers(a, b):
    result = a * b
    print("Product: ", result)


add_numbers(10, 5)
add_numbers(20, 7)

multiply_numbers(4, 6)
multiply_numbers(8, 3)

number1 = float(input("ENTER FIRST NUMBER: "))
number2 = float(input("ENTER SECOND NUMBER: "))

add_numbers(number1, number2)
multiply_numbers(number1, number2)