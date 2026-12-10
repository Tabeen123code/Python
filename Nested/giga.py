level = input("What is your level (G/S/P): ").upper()
total = float(input("What is your total amount : "))

if level == "G":
    if total > 200:
        discount = 0.25
elif level == "S":
    if total > 150:
        discount = 0.15

print(f"Final price : TK{total * (1-discount):.2f}")