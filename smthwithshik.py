import random
import tkinter as tk

COMPLIMENTS = ["You are a coding legend ⭐", "Your code is fire 🔥", "You make bugs run away 🐛", "You could build the next Minecraft 🧱"]

MAX_LEN = 15

window = tk.Tk()
window.title("Greeting App")
window.geometry("420x250")

tk.Label(window, text="Enter your name: ", font=("Arial", 13)).pack(pady=10)
name_entry = tk.Entry(window, font=("Arial", 13))
name_entry.pack()
name_entry.focus()

counter = tk.Label(window, text=f"Characters: 0 / {MAX_LEN}")
counter.pack()
greeting = tk.Label(window, text="", font=("Arial", 13), wraplength=300)
greeting.pack(pady=15)

def greet(event=None):
    name = name_entry.get().strip()
    if name == "":
        greeting.config(text="Please enter your name first.")
    else:
        greeting.config(text=f"Hello, {name}! {random.choice(COMPLIMENTS)}")

def clear(event=None):
    name_entry.delete(0, tk.END)
    greeting.config(text="")
    update_counter()

def update_counter(event=None):
    length = len(name_entry.get())
    colour = "red" if length > MAX_LEN else "black"
    counter.config(text=f"Characters: {length} / {MAX_LEN}", fg=colour)

tk.Button(window, text="Greet", command=greet).pack()
name_entry.bind("<Return>", greet)
name_entry.bind("<KeyRelease>", update_counter)
window.bind("<Escape>", clear)

window.mainloop()