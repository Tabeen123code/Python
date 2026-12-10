class BankAccount:
    def __init__(self, owner, balance=1000):
        self.owner = owner
        self.balance = balance
        self.tranactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.tranactions.append(("Deposit", amount))
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > 0 and amount < self.balance:
            self.balance -= amount
            self.tranactions.append(("Withdraw", amount))
            print("Withdrawal Successful.")
        else:
            print("Invalid Amount.")

    def show_balance(self):
        print("Balance: ", self.balance)

    def show_statement(self):
        print("Account: ", self.owner)

        for action, amount in self.tranactions:
            print(action, ":", amount)

        print("Balance: ", self.balance)

account = BankAccount("Tahmid", 1000)

account.deposit(1000)
account.withdraw(500)
account.deposit(2000)

account.show_balance()
account.show_statement()