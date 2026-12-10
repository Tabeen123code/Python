import tkinter as tk

stats = {
    "Name": "Mohammad Tahmid Khan",
    "Age": "11 years",
    "School year": "Grade 5",
    "Favourite game": "Geeometry Dash",
    "Favourite food": "Chicken",
    "Favourite subject": "Computer Science",
    "Hobby": "Art and Drawing",
}

window = tk.Tk()
window.title("My Profile Card")
window.geometry("420x390")
window.config(bg="#D6EAF8")

heading = tk.Label(window, text=" My Profile Card ", font=("Arial", 20, "bold"), bg="#D6EAF8", fg="#154360"
)
heading.grid(row=0, column=0, columnspan=2, pady=20)

row = 1

for fact, answer in stats.items():

    tk.Label(window, text=fact + ":", font=("Arial", 12, "bold"), bg="#D6EAF8", fg="#154360").grid(row=row, column=0, sticky="w", padx=(25, 15), pady=7)

    tk.Label(window, text=answer, font=("Arial", 12), bg="#D6EAF8", fg="#8E44AD").grid(row=row, column=1, sticky="w", pady=7)

    row += 1

motto = tk.Label(window, text="Dream strong, stay curious, and keep creating" , font=("Arial", 11, "italic", "bold"), bg="#D6EAF8", fg="#C0392B")
motto.grid(row=row, column=0, columnspan=2)

window.mainloop()