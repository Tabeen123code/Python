weather = input("Is it sunny, rainy or cold: ").lower()
temp = int(input("What temperature is it(C'): "))

if weather == "sunny" and temp >=25:
    print("Wear sunscreen")
elif weather == "rainy" or temp <=9:
    print("Bring an umbrella")
else:
    print("Have a cool day")