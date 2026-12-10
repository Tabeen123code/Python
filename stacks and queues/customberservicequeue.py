customers = ["Aman", "Sara", "Jim"]

print("Queue: ", customers)

customers.append("Faco")

served = customers.pop(0)
print("Serving: ", served)

customers.insert(0, "Emergency Customer")

if len(customers) > 2:
    del customers[2]

print("\nCurrent Queue")
for customer in customers:
    print("-", customer)

print("People waiting: ", len(customers))