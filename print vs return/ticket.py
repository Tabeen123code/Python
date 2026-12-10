def ticket_cost(price, tickets):
    total = price * tickets
    return total

price = float(input("Enter ticket price: "))
tickets = int(input("How many tickets: "))

total = ticket_cost(price, tickets)

print("Total ticket cost:", total)

service_fee = total * 0.05

print("Service Fee:", service_fee)

print("Final Cost:", total + service_fee)