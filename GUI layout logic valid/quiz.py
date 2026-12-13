import tkinter as tk

questions = [
    ("What is 2 + 2?", "4"),
    ("What color is the sky?", "blue"),
    ("How many days in a week?", "7"),
    ("What animal says meow?", "cat"),
    ("What is the opposite of hot?", "cold"),
]

number = 0
score = 0

def show_question():
    question_label.config(text=questions[number][0])
    entry.delete(0, tk.END)
    result_label.config(text="")

def submit():
    global number, score
    answer = entry.get().strip().lower()
    if answer == questions[number][1].lower():
        result_label.config(text="Correct!", fg="green")
        score += 1
    else:
        result_label.config(text=f"Incorrect! The correct answer is: {questions[number][1]}")
    number += 1
    if number < len(questions):
        window.after(1000, show_question)
    else:
        window.after(1000, finish)

def finish():
    question_label.config(text=f"Quiz finished! Your score: {score}/{len(questions)}")
    result_label.config(text="")
    button.config(state="disabled")


window = tk.Tk()
window.title("Good Quiz")
window.geometry("400x300")

question_label = tk.Label(window, font=("Arial", 15))
question_label.pack(pady=11)

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text="Submit", command=submit)
button.pack(pady=5)

result_label = tk.Label(window)
result_label.pack()

show_question()

window.mainloop()