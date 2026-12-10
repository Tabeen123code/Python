class BankAcc:

    interest_rate = 0.05
    
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def show_info(self):
        interest = self.balance * BankAcc.interest_rate

        print("Owner: ", self.owner)
        print("Balance: ", self.balance)
        print("Interest: ", interest)

account1 = BankAcc("Joey", 1000)
account2 = BankAcc("Chandler", 2000)

account1.show_info()
account2.show_info()

BankAcc.interest_rate = 0.03

account1.show_info()
account2.show_info()

