from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod

    def pay(self, amount):
        pass


class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using credit card,")

class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using cash.")

class OnlinePayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using online payment.")

credit = CreditCardPayment()
cash = CashPayment()
online = OnlinePayment()

credit.pay(200)
cash.pay(50)
online.pay(150)