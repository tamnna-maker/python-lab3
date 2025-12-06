# Mini Library System (Very Simple Version)

class Book:
    def __init__(self, title, author, isbn, status="Available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def display(self):
        print(f"{self.title} | {self.author} | {self.isbn} | {self.status}")


library = []    
filename = "library.txt"



# Add Book

def add_book():
    title = input("Enter title: ")
    author = input("Enter author: ")
    isbn = input("Enter ISBN: ")

    book = Book(title, author, isbn)
    library.append(book)
    print("Book added successfully!\n")

# Search Book

def search_book():
    key = input("Enter title or ISBN to search: ")

    for book in library:
        if book.title == key or book.isbn == key:
            print("Book found:")
            book.display()
            return
    print("Book not found.\n")



# Remove Book

def remove_book():
    isbn = input("Enter ISBN to remove: ")

    for book in library:
        if book.isbn == isbn:
            library.remove(book)
            print("Book removed.\n")
            return
    print("Book not found.")
# Save to Text File
def save_records():
    try:
        with open(filename, "w") as f:
            for book in library:
                f.write(f"{book.title},{book.author},{book.isbn},{book.status}\n")
        print("Records saved to library.txt\n")
    except:
        print("Error writing to file.\n")



# Load from Text File

def load_records():
    try:
        with open(filename, "r") as f:
            library.clear()
            for line in f:
                title, author, isbn, status = line.strip().split(",")
                library.append(Book(title, author, isbn, status))
        print("Records loaded from library.txt\n")
    except FileNotFoundError:
        print("File not found. No data loaded.\n")



# Display All Books

def display_all():
    if not library:
        print("No books in library.\n")
        return

    print("\nTitle | Author | ISBN | Status")
    print("-------------------------------------")
    for book in library:
        book.display()
    print()



# Menu

def menu():
    while True:
        print("----- Mini Library System -----")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Remove Book")
        print("4. Display All Books")
        print("5. Save Records")
        print("6. Load Records")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            search_book()
        elif choice == "3":
            remove_book()
        elif choice == "4":
            display_all()
        elif choice == "5":
            save_records()
        elif choice == "6":
            load_records()
        elif choice == "7":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


# Run program
menu()
