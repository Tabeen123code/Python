cup = input("Coffee or tea? : ").lower()

if cup == "coffee":
    size = input("What size (S/M/L) : ").upper()
    if size == "L":
        print("1TK extra for L.")
elif cup == "tea":
    sugar = input("How much sugar (0-3): ")
    if sugar == "0":
        print("Sugar-free labeled.")