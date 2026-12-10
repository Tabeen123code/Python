def calculate_total(price, quantity):
    return price * quantity

def calcutate_discount(price, percentage):
    return price * percentage/100

price = float(input("Enter item price: "))
quantity = int(input("Enter quantity: "))
discount_percentage = float(input("Enter discount percentage: "))

total = calculate_total(price, quantity)

discount = calcutate_discount(total, discount_percentage)

final_price = total - discount

print("---------SHOPPING SUMMARY---------")
print("Original total: ", total)
print("Discount: ", discount)
print("Final Price: ", final_price)