import tkinter as tk

window = tk.Tk()
window.title("Magical Button")
window.geometry("400x300")

def wake_up():
    robot.config(text="I am awake", fg="#239119")

def sleep():
    robot.config(text="I am  a sleeping robot", fg="#585540")

robot = tk.Label(window, text="I am a sleeping robot", font=("Arial", 15), fg="#585540")
robot.pack(pady=30)

tk.Button(window, text="Wake Up", command=wake_up).pack(pady=5)
tk.Button(window, text="Sleep", command=sleep).pack(pady=5)

window.mainloop()