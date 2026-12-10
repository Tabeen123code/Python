products = {
    1: ["Laptop", 50000],
    2: ["Mouse", 500],
    3: ["Keyboard", 1000]
}

cart = []

discount_codes = {"SAVE10", "SAVE20"}

order_queue = []

order_history = []

undo_stack = []

while True:
    print("\n===== E-COMMERCE SYSTEM =====")
    print("1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Apply Discount")
    print("5. Place Order")
    print("6. Process Order")
    print("7. Order History")
    print("8. Undo Last Add")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for pid, item in products.items():
            print(pid, item[0], "Tk", item[1])

    elif choice == "2":
        pid = int(input("Enter product ID: "))

        if pid in products:
            cart.append(pid)
            undo_stack.append(pid)
            print("Product added!")
        else:
            print("Invalid product ID!")

    elif choice == "3":
        total = 0

        for pid in cart:
            print(products[pid][0], "Tk", products[pid][1])
            total += products[pid][1]

        print("Total: Tk", total)

    elif choice == "4":
        code = input("Enter discount code: ").upper()

        if code in discount_codes:
            print("Valid discount code!")

            if code == "SAVE10":
                print("10% discount available")
            else:
                print("20% discount available")
        else:
            print("Invalid discount code!")

    elif choice == "5":
        if len(cart) == 0:
            print("Cart is empty!")
        else:
            name = input("Enter customer name: ")
            total = 0
            items = []

            for pid in cart:
                items.append(products[pid][0])
                total += products[pid][1]

            order = (name, tuple(items), total)
            order_queue.append(order)
            order_history.append(order)

            print("Order placed successfully!")
            print("Total: Tk", total)

            cart.clear()
            undo_stack.clear()

    elif choice == "6":
        if len(order_queue) > 0:
            order = order_queue.pop(0)
            print("Order processed:", order)
        else:
            print("No pending orders!")

    elif choice == "7":
        for order in order_history:
            print(order)

    elif choice == "8":
        if undo_stack:
            pid = undo_stack.pop()

            if pid in cart:
                cart.remove(pid)
                print("Last added product removed!")
            else:
                print("Product is no longer in cart.")
        else:
            print("Nothing to undo!")

    elif choice == "9":
        print("Thank you!")
        break