
import json
import os

books = []
issued_books = []


def save_data():
    data = {
        "books": books,
        "issued_books": issued_books
    }

    with open("library_data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    global books, issued_books

    if os.path.exists("library_data.json"):
        with open("library_data.json", "r") as file:
            data = json.load(file)

        books = data.get("books", [])
        issued_books = data.get("issued_books", [])


def add_book():
    print("\n--- Add New Book ---")

    book_id = input("Enter Book ID: ").strip()

    if any(book["id"] == book_id for book in books):
        print("Book ID already exists!")
        return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    if not book_id or not title or not author:
        print("All fields are required!")
        return

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }

    books.append(book)
    save_data()

    print("Book added successfully!")


def view_books():
    print("\n--- All Books ---")

    if not books:
        print("No books available.")
        return

    for book in books:
        status = "Available" if book["available"] else "Issued"

        print("\nBook ID:", book["id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", status)


def search_book():
    search = input("Enter book title to search: ").strip().lower()

    found = False

    for book in books:
        if search in book["title"].lower():
            print("\nBook ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Status:",
                  "Available" if book["available"] else "Issued")
            found = True

    if not found:
        print("Book not found.")


def issue_book():
    print("\n--- Issue Book ---")

    book_id = input("Enter Book ID: ").strip()

    for book in books:
        if book["id"] == book_id:

            if not book["available"]:
                print("This book is already issued.")
                return

            student = input("Enter Student Name: ").strip()

            if not student:
                print("Student name is required.")
                return

            book["available"] = False

            issued_books.append({
                "book_id": book_id,
                "book_title": book["title"],
                "student": student
            })

            save_data()
            print("Book issued successfully!")
            return

    print("Book ID not found.")


def return_book():
    print("\n--- Return Book ---")

    book_id = input("Enter Book ID: ").strip()

    for record in issued_books:
        if record["book_id"] == book_id:

            for book in books:
                if book["id"] == book_id:
                    book["available"] = True
                    break

            issued_books.remove(record)
            save_data()

            print("Book returned successfully!")
            return

    print("No issued record found for this book.")


def view_issued_books():
    print("\n--- Issued Books ---")

    if not issued_books:
        print("No books are currently issued.")
        return

    for record in issued_books:
        print("\nBook ID:", record["book_id"])
        print("Book Title:", record["book_title"])
        print("Student Name:", record["student"])


load_data()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. View Issued Books")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        view_issued_books()

    elif choice == "7":
        save_data()
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
