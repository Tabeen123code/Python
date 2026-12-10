cart = {
    "apple" : 2, 
    "milk" : 1, 
    "bread" : 2
}

print("Cart: ", cart)

print("Apples: ", cart["apple"])
print("Milk: ", cart.get("milk"))

cart["eggs"] = 12

cart["milk"] = 3

cart["apple"] += 1

remove = cart.pop("bread")

print("Removed Quantity: ", remove)
print("Updated Cart: ", cart)

product = input("Enter a product: ")

if product in cart:
    print("Quantity: ", cart[product])
else:
    print("Product is not in the cart.")

print("\nProducts")

for product in cart.keys():
    print(product)

print("===Get Shopping Cart===")

for product, quantity in cart.items():
    print(product, "-", quantity)

print("Quantities: ")

for quantity in cart.values():
    print(quantity)