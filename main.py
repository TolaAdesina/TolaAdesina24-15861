from library_manager import create_book, borrow_book, return_book
from file_handler import save_book, load_books, save_all_books


def main():
    print("=== Library Management System ===")
    books = load_books()

    while True:
        print("\n1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. View Books")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")

            book = create_book(title, author)
            books.append(book)
            save_book(book)
            print("Book added successfully.")

        elif choice == "2":
            title = input("Enter book title to borrow: ")
            for book in books:
                if book["title"].lower() == title.lower() and book["status"] == "Available":
                    borrow_book(book)
                    save_all_books(books)
                    print("Book borrowed successfully.")
                    break
            else:
                print("Book not available.")

        elif choice == "3":
            title = input("Enter book title to return: ")
            for book in books:
                if book["title"].lower() == title.lower() and book["status"] == "Borrowed":
                    return_book(book)
                    save_all_books(books)
                    print("Book returned successfully.")
                    break
            else:
                print("Book not found.")

        elif choice == "4":
            print("\n--- Books ---")
            for book in books:
                print(f"{book['title']} by {book['author']} - {book['status']}")

        elif choice == "5":
            print("Exiting Library Management System...")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
