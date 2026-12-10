accounts = {
    "101" : {"name" : "Aman", "balance" : 5000}, 
    "102" : {"name" : "Samir", "balance" : 6000}
}

transactions = []

undo_stack = []

support_queue = []

active_accounts = {"101", "102"}

bank_info = ("Smartbank", "Dhaka", "BD")

print("Bank :", bank_info[0])

while True:
    print("\n=====SMART BANK=====")
    print("1. Check account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Undo last transaction")
    print("5. Join support queue")
    print("6. Serve customers")
    print("7. View transactions")
    print("8. View active accounts")
    print("9. Exit")

    choice = input("Choose: ")

    if choice == "1":
        account = input("Enter account number: ")

        if account in accounts:
            print("Customers: ", accounts[account]["name"])
            print("Balance: ", accounts[account]["balance"])
        else:
            print("Account not found")

    elif choice == "2":
        account = input("Account number: ")
        amount = int(input("Deposit amount: "))

        if account in accounts:
            accounts[account]["balance"] += amount
            transaction = (account, "Deposit", amount)
            transactions.append(transaction)
            undo_stack.append(transaction)
            print("Deposit successful.")

    elif choice == "3":
        account = input("Account number: ")
        amount = int(input("Withdrawal amount: "))

        if account in accounts and accounts[account]["balance"] >= amount:
            accounts[account]["balance"] -= amount
            transaction = (account, "Withdraw", amount)
            transactions.append(transaction)
            undo_stack.append(transaction)
            print("Withdrawal successful")
        else:
            print("Insufficient funds or invalid account.")

    elif choice == "4":
        if undo_stack:
            account, action, amount = undo_stack.pop()

            if action == "Deposit":
                accounts[account]["balance"] -= amount
            elif action == "Withdraw":
                accounts[account]["balance"] += amount

            print("Last transaction undone.")
        else:
            print("Nothing to undo.")

    elif choice == "5":
        customer = input("Customer name: ")
        support_queue.append(customer)
        print(customer, "joined the support queue")

    elif choice == "6":
        if support_queue:
            customer = support_queue.pop(0)
            print("Now serving: ", customer)
        else:
            print("No customers waiting.")

    elif choice == "7":
        print("\nTransactions")
        for account, action, amount in transactions:
            print(account, "-", action, "-", amount)

    elif choice == "8":
        print("Active accounts", active_accounts)

    elif choice == "9":
        break