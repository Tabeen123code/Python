class Library:
    def __init__(self, book, author):
        self.book = book
        self.author = author

    def display_info(self):
        print(f"Books name: {self.book}, Books author: {self.author}")

book = Library("Diary of A wimpy Kid", "Jeff Kinney")
book2 = Library("Charlie and the Chocolate Factory", "Roadh Dahlf")
book3 = Library("Jujutsu Kaisan 30", "Yahumaga Sunkera")

print("Book 1: ")
book.display_info()

print("Book 2: ")
book2.display_info()

print("Book 3: ")
book3.display_info()