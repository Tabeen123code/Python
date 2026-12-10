balance = 1000

while True:
    print("1. Withdraw | 2. Deposit | 3. Check Balance | 4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        amount = float(input("Amount to withdraw: "))
        if amount > balance:
            print("Insufficent Funds")
        else:
            balance -= amount
            print("Withdrawal Successful")

    elif choice == "2":
        amount = float(input("Amount to deposit: "))
        balance += amount
        print("Deposit Successful")

    elif choice == "3":
        print("Balance: ", balance)

    elif choice == "4":
        print("Thanks for banking with us")
        break
    else:
        print("Invalid input. Try again")