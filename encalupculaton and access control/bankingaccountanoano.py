class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Deposit must be greater than 0.")

    def withdraw(self, amount):
        if amount < 0:
            print("Withdrawal amount must be greater than 0.")
        elif amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount
            print("Withdrawal successful.")

account = BankAccount("Aman", 5000)
print("Balance: ", account.get_balance())
account.deposit(1000)
account.withdraw(2000)

account.deposit(-500)
account.withdraw(10000)