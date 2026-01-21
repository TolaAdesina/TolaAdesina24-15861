def save_book(book):
    with open("books.txt", "a") as file:
        file.write(f"{book['title']},{book['author']},{book['status']}\n")


def load_books():
    books = []
    try:
        with open("books.txt", "r") as file:
            for line in file:
                title, author, status = line.strip().split(",")
                books.append({
                    "title": title,
                    "author": author,
                    "status": status
                })
    except FileNotFoundError:
        pass
    return books


def save_all_books(books):
    with open("books.txt", "w") as file:
        for book in books:
            file.write(f"{book['title']},{book['author']},{book['status']}\n")
