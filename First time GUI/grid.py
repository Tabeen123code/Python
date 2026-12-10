import tkinter as tk

stats = {
    "Name": "Pixel the Cat",
    "Age": "3 years",
    "Speed": "9 / 10",
    "Favourite food": "Tuna",
    "Special skill": "Sleeping on keyboards",
}

window = tk.Tk()
window.title("Stats Card")
window.geometry("380x260")
window.config(bg="#bddeee")

heading = tk.Label(window, text="Cat Stats", font=("Arial", 17, "bold"), bg="#bddeee")
heading.grid(row=0, column=0, columnspan=2, pady=12)

row = 1
for stat, value in stats.items():
    tk.Label(window, text=stat + ":", font=("Arial", 12, "bold"), bg="#bddeee").grid(row=row, column=0, sticky="w", padx=(20, 10), pady=4)
    tk.Label(window, text=value + ":", font=("Arial", 12), bg="#bddeee", fg="#780096").grid(row=row, column=1, sticky="w", pady=4)
    row += 1

window.mainloop()