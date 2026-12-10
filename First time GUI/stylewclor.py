import tkinter as tk

BG = "#1e293b"

window = tk.Tk()
window.title("Football Competition")
window.geometry("500x300")
window.config(bg=BG)

title = tk.Label(window, text="CUP FINAL", font=("Arial", 30, "bold"), fg="gold", bg=BG)
title.pack(pady=(25, 30))

teams = tk.Label(window, text="Squid Warriors vs Upatolia Gangnam Style", font=("Verdana", 19), fg="white", bg=BG)
teams.pack(pady=5)

when = tk.Label(window, text="December 25 - School Field", font=("Arial", 13, "italic"), fg="white", bg="#22a06b", padx=19, pady=11)
when.pack(pady=15)

extra = tk.Label(window, text="First 5 fans get 1000 TK.", font=("Comic Sans MS", 13), fg="#e58a2b", bg=BG)
extra.pack()

window.mainloop()