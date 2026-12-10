burger = ("Burger", 250, "main")
pizza = ("Pizza", 400, "main")
juice = ("Juice", 100, "drink")

menu = (burger, pizza, juice)

print("Menu: ", menu)
print("First item: ", menu[0])
print("First item name: ", menu[0][0])
print("First item price: ", menu[0][1])




print("First two items: ", menu[:2])

for name, price, category in menu:
    print(name, "-", price, "-", category)




print("Is burger available: ", burger in menu)
print("Is pizza available: ", pizza in menu)

desserts = (
    ("Cake", 150, "desserts"), 
    ("Ice-Cream", 120, "desserts")
)

full_menu = menu + desserts

print("Full menu: ", full_menu)




offers = ("Special",) * 3
print("Offers: ", offers)