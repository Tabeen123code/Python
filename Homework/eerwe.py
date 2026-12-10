
class DigitalWallet:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin
        self.__transactions = []

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__transactions.append(f"Deposit: {amount}")
        else:
            print("Invalid deposit")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.__transactions.append(f"Withdraw: {amount}")
        else:
            print("Invalid withdrawal")

    def check_pin(self, pin):
        return pin == self.__pin

    def change_pin(self, old, new):
        if old == self.__pin and len(new) == 4 and new.isdigit():
            self.__pin = new
        else:
            print("Invalid PIN change")

    def history(self):
        print(self.__transactions)


wallet = DigitalWallet(100, "1234")
wallet.deposit(50)
wallet.withdraw(30)
print(wallet.get_balance())
print(wallet.check_pin("1234"))
wallet.change_pin("1234", "5678")
wallet.history()

print(wallet.__balance)