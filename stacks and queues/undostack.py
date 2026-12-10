history = []

while True:
    print("1. Type text")
    print("2. Undo")
    print("3. View history")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        text = input("Input text: ")
        history.append(text)
        print("Saved: ", text)

    elif choice == "2":
        if len(history) > 1:
            removed = history.pop
            print("Undone: ", removed)
            print("Current: ", history[-1])
        else:
            print("Nothing to undo.")

    elif choice == "3":
        print("History: ", history)

    elif choice == "4":
        break