import tkinter as tk

expenses = []

def validate(name, amount, category):
    if name.strip() == "":
        return "Please enter an expense name."
    try:
        amount = float(amount)
    except ValueError:
        return "Numbers only, please!"
    if amount <= 0:
        return "Amount must be positive."
    if category.title() not in ["Food", "Games", "Other"]:
        return "Enter Food, Games or Other."
    return "OK"

def add_expense():
    name = name_entry.get()
    amount = amount_entry.get()
    category = category_entry.get().title()

    message = validate(name, amount, category)

    if message != "OK":
        result_label.config(text=message, fg="red")
        return

    expenses.append({"name": name,"amount": float(amount),"category": category})

    update()
    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    result_label.config(text="Expense added!", fg="green")


def update():
    total = sum(x["amount"] for x in expenses)
    count_label.config(text=f"Expenses: {len(expenses)}")
    total_label.config(text=f"Total: £{total:.2f}")

def show():
    if len(expenses) == 0:
        result_label.config(text="No expenses yet.", fg="red")
        return

    total = sum(expense["amount"] for expense in expenses)
    average = total / len(expenses)
    biggest = max(expenses, key=lambda expense: expense["amount"])

    food = 0
    games = 0
    other = 0

    for expense in expenses:
        if expense["category"] == "Food":
            food += expense["amount"]
        elif expense["category"] == "Games":
            games += expense["amount"]
        else:
            other += expense["amount"]

    result = f"Total: £{total:.2f}\n"
    result += f"Average: £{average:.2f}\n"
    result += f"Most expensive: {biggest['name']}\n"
    result += f"Food: £{food:.2f}\n"
    result += f"Games: £{games:.2f}\n"
    result += f"Other: £{other:.2f}"

    result_label.config(text=result, fg="green")

def reset():
    expenses.clear()
    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    count_label.config(text="Expenses: 0")
    total_label.config(text="Total: £0.00")
    result_label.config(text="Result:", fg="black")

window = tk.Tk()
window.title("Pocket Money Tracker")
window.geometry("400x400")

tk.Label(window, text="Pocket Money Tracker",  font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=4, pady=10)

tk.Label(window, text="Expense Name").grid(row=1, column=0, columnspan=2, sticky="w", padx=10)
name_entry = tk.Entry(window, width=15)
name_entry.grid(row=1, column=2, columnspan=2)

tk.Label(window, text="Amount (£)").grid(row=2, column=0, columnspan=2, sticky="w", padx=10)
amount_entry = tk.Entry(window, width=15)
amount_entry.grid(row=2, column=2, columnspan=2)

tk.Label(window, text="Category").grid(row=3, column=0, columnspan=2, sticky="w", padx=10)
category_entry = tk.Entry(window, width=15)
category_entry.grid(row=3, column=2, columnspan=2)

tk.Button(window, text="Add Expense", command=add_expense).grid(row=4, column=0, pady=12)

tk.Button(window, text="Summary", command=show).grid(row=4, column=1)

tk.Button(window, text="Reset", command=reset).grid(row=4, column=2)

count_label = tk.Label(window, text="Expenses: 0")
count_label.grid(row=5, column=0, columnspan=4, pady=5)

total_label = tk.Label(window, text="Total: £0.00")
total_label.grid(row=6, column=0, columnspan=4)

result_label = tk.Label(window, text="Result:", font=("Arial", 11))
result_label.grid(row=7, column=0, columnspan=4, pady=15)

window.mainloop()