class Payment:
    def process_payment(self, amount):
        print("Processing Payment: ", amount)

class CashPayment(Payment):
    def process_payment(self, amount):
        print(f"Cash Payment received ${amount}.")

class CardPayment(Payment):
    def process_payment(self, amount):
        fee = amount * 0.02
        total = amount + fee
        print(f"Card Payment: ${total:.2f}")

class OnlinePayment(Payment):
    def process_payment(self, amount):
        print(f"Online Payment verified: ${amount}.")

payments = [
    CardPayment(), 
    CashPayment(), 
    OnlinePayment()
]

for payment in payments:
    payment.process_payment(100)