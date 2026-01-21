def create_book(title, author, status="Available"):
    return {
        "title": title,
        "author": author,
        "status": status
    }


def borrow_book(book):
    book["status"] = "Borrowed"


def return_book(book):
    book["status"] = "Available"
