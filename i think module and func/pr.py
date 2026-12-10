def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
def calculate_total(price, quantity, tax_rate):
    subtotal = multiply(price, quantity)
    tax = multiply(subtotal, tax_rate)
    return add(subtotal, tax)

totaal = calculate_total(20, 3, 100)
print("Total: ", totaal)