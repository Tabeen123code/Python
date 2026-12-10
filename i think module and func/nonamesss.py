import random
import math

def generate_booking_id():
    return "CW" + str(random.randint(1000, 9999))

def get_ticket_price(ticket_type):
    if ticket_type == "student":
        return 20
    elif ticket_type == "regular":
        return 30
    else:
        return 0

def calculate_service_fee(price):
    return math.ceil(price * 0.10)

def calculate_discount(price):
    if price >= 30:
        return price + 0.10
    return 0

def final_price(price, fee, discount):
    return price + fee - discount

def display_booking(name, booking_id, price, fee, discount, total):
    print("\n-----Booking Summary----\n")
    print("Name: ", name)
    print("Boking ID: ", booking_id)
    print("Ticket price: $" + str(price))
    print("Servie fee: $" + str(fee))
    print("Discount: $" + str(int(discount)))
    print("Final price: $" + str(int(total)))
    print("\n Booking Comformed")

print("\n==--==Coding Workshop Booking==--==")
name = input("\nEnter your name: ")
ticket_type = input("Enter your ticket type(student/regular): ").lower()

if ticket_type not in ["student", "regular"]:
    print("Invalid ticket type. Please choose student or regular.")
else:
    booking_id = generate_booking_id()
    price = get_ticket_price(ticket_type)
    fee = calculate_service_fee(price)
    discount = calculate_discount(price)
    total = final_price(price, fee, discount)

    display_booking(name, booking_id, price, fee, discount, total)