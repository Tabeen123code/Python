import tkinter as tk

window = tk.Tk()
window.title("Echo App")
window.geometry("400x300")

tk.Label(window, text="Type anything: ", font=("Arial", 12)).pack(pady=10)
text_entry = tk.Entry(window, width=30, font=("Arial", 13))
text_entry.pack()

result = tk.Label(window, text="", font=("Arial", 12))
result.pack(pady=15)

def show_text():
    text = text_entry.get().strip()
    if text == "":
        result.config(text="Please type something first.", fg="blue")
    else:
        result.config(text=f"You typed: {text} ({len(text)} characters).", fg="black")

def clear():
    text_entry.delete(0, tk.END)
    result.config(text="")

tk.Button(window, text="Show Text", command=show_text).pack(padx=(110, 10), side="left")
tk.Button(window, text="Clear", command=clear).pack(side="left")

window.mainloop()