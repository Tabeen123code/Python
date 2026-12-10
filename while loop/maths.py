print("Maths Practice(type 'quit' to leave)")

while True:
    num1 = input("First Number: ")
    if num1 == "quit" : break

    num2 = input("Second Number: ")
    if num2 == "quit" : break

    print(f"{num1} + {num2} = {int(num1)+int(num2)}")