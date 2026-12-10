def shopping_total(price, quantity, discount):
    total = price * quantity

    discount_amount = total * (discount / 100)

    final_price = total - discount_amount

    return final_price

price = float(input("Enter item price: "))
quantity = int(input("Enter quantity: "))
discount_percentage = float(input("Enter discount percentage: "))

final_price = shopping_total(
    price=price, 
    quantity=quantity, 
    discount=discount_percentage
)

print("Final Price: ", final_price)