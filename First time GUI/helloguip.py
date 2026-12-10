import tkinter as tk

window = tk.Tk()
window.title("My first app.")
window.geometry("400x300")

hello = tk.Label(window, text="Hello, Oscar. Welcome to Tkinter.")
hello.pack(pady=30)

favourite = tk.Label(window, text="My Favourite game: Geometry Dash")
favourite.pack()

window.mainloop()