import random
import math
import datetime

def generate_order_id():
    return random.randint(1000, 9999)

def calculate_subtotal(price, quantity):
    return price * quantity

def calculate_discount(subtotal):
    if subtotal >= 1000:
        return subtotal * 0.10
    elif subtotal >= 500:
        return subtotal * 0.05
    return 0

def calculate_delivery_fee(delivery_type):
    if delivery_type == "express":
        return 80
    else:
        return 50

def calculate_final_total(subtotal, discount, delivery_fee):
    total = subtotal - discount + delivery_fee
    return math.ceil(total)

def get_delivery_date(delivery_type):
    today = datetime.date.today()
    if delivery_type == "express":
        days = 1
    else:
        days = 3
    return  today + datetime.timedelta(days=days)

def display_over(name, order_id, subtotal, discount, delivery_fee, total, delivery_date):
    print("\nCustomer Summary\n")
    print("Customer: ", name)
    print("Order ID: ", order_id)
    print("\nSubtotal: $" + str(int(subtotal)))
    print("Discount: $" + str(int(discount)))
    print("Delivery Fee: $" + str(int(delivery_fee)))
    print("Final Total: $" + str(int(total)))
    print("Estimated delivery date: ", delivery_date)
    print("\nOrder placed successfully.")