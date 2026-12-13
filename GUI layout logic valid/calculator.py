import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("400x300")

def read_numbers():
    try:
        return float(first_entry.get()), float(second_entry.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers.")
        return 0, 0

def add():
    a, b = read_numbers()
    result_label.config(text=f"Result: {a + b}")

def subtract():
    a, b = read_numbers()
    result_label.config(text=f"Result: {a - b}")

def multiply():
    a, b = read_numbers()
    result_label.config(text=f"Result: {a * b}")

def divide():
    a, b = read_numbers()
    if b == 0:
        result_label.config(text="Cannot divide by zero.")
    else:
        result_label.config(text=f"Result: {a / b}")

tk.Label(window, text="Mini Calculator", font=("Arial", 17, "bold")).grid(row=0, column=0, columnspan=4, pady=10)
tk.Label(window, text="First Number:").grid(row=1, column=0, padx=10, sticky="w", columnspan=2)
first_entry = tk.Entry(window, width=13)
first_entry.grid(row=1, column=2, pady=5, columnspan=2)
tk.Label(window, text="Second Number: ").grid(row=2, column=0, sticky="w", columnspan=2, padx=10)
second_entry = tk.Entry(window, width=13)
second_entry.grid(row=2, column=2, pady=5, columnspan=2)

tk.Button(window, text="+", width=5, command=add).grid(row=3, column=0, pady=11)
tk.Button(window, text="-", width=5, command=subtract).grid(row=3, column=1)
tk.Button(window, text="*", width=5, command=multiply).grid(row=3, column=2)
tk.Button(window, text="/", width=5, command=divide).grid(row=3, column=3)

result_label = tk.Label(window, text="Result: ", font=("Arial", 15))
result_label.grid(row=4, column=0, columnspan=4)

window.mainloop()