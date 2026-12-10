history = [
    "google.com", 
    "youtube.com", 
    "github.com"
]

print("Current page: ", history[-1])

page = input("Enter a website: ")
history.append(page)

print("Current page: ", history[-1])

if len(history) > 1:
    history.pop()
    print("Now showing: ", history[-1])
else:
    print("No previous page.")

index = int(input("Enter history page to delete: "))

if 0 < index < len(history):
    del history[index]

print("\nBrowser History")
for page in history:
    print("-", page)