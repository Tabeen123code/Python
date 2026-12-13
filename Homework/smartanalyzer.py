import tkinter as tk

window = tk.Tk()
window.title("Smart Text Analyzer")
window.geometry("450x420")
window.config(bg="#EAF4FF")

tk.Label(window, text="Smart Text Analyzer",
         font=("Arial", 18, "bold"),
         bg="#EAF4FF", fg="#263A80").pack(pady=15)

tk.Label(window, text="Enter a sentence:",
         font=("Arial", 12),
         bg="#EAF4FF").pack(pady=5)

text_entry = tk.Entry(window, width=35,
                      font=("Arial", 13))
text_entry.pack(pady=5)

counter = tk.Label(window, text="Characters: 0",
                   bg="#EAF4FF", fg="#555555")
counter.pack(pady=5)

result = tk.Label(window, text="",
                  font=("Arial", 12),
                  bg="#D6E8FF", fg="#263A80",
                  width=35, height=7)
result.pack(pady=15)


def analyze(event=None):
    text = text_entry.get().strip()

    if text == "":
        result.config(text="Please enter some text first.",
                      fg="red")
    else:
        words = text.split()
        characters = len(text_entry.get())
        word_count = len(words)

        vowels = 0
        for letter in text.lower():
            if letter in "aeiou":
                vowels += 1

        longest = max(words, key=len)

        message = ""

        if word_count < 5:
            message = "\nShort and sweet!"
        elif word_count > 20:
            message = "\nWow! You wrote a lot!"
        else:
            message = "\nNice sentence!"

        result.config(text=f"Characters: {characters}\n"
                 f"Words: {word_count}\n"
                 f"Vowels: {vowels}\n"
                 f"Longest Word: {longest}"
                 f"{message}",
            fg="#176B45"
        )


def clear(event=None):
    text_entry.delete(0, tk.END)
    result.config(text="")
    counter.config(text="Characters: 0")


def count_characters(event=None):
    text = text_entry.get()
    counter.config(text=f"Characters: {len(text)}")


tk.Button(window, text="Analyze",
          command=analyze,
          bg="#536DFE", fg="white",
          font=("Arial", 11, "bold"),
          width=15).pack(pady=5)

tk.Button(window, text="Clear",
          command=clear,
          bg="#FF7043", fg="white",
          font=("Arial", 11, "bold"),
          width=15).pack(pady=5)

text_entry.bind("<Return>", analyze)
text_entry.bind("<KeyRelease>", count_characters)
window.bind("<Escape>", clear)

window.mainloop()