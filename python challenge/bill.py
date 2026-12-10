bill = int(input("Enter your bill: "))

if bill >= 500:
    discount = bill * 0.20
elif bill >= 300:
    discount = bill * 0.10
else:
    discount = 0

final_bill = bill - discount

print("Original bill", bill)
print("Discount applied", discount)
print("Final price", final_bill)