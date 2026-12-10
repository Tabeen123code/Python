total = 0

while True:
    item = input("Enter item name(or type 'done' when finished): ")
    if item.lower() == "done":
        break
    price = float(input(f"Enter price of your {item}: TK "))
    total += price

print(f"\nTotal bill amount = TK {total}")