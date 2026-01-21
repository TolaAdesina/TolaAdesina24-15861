# LibraryManagementSystem

NAME = ADESINA OMOTOLA
MATRIC NO = 24/15861
DEPARTMENT = Computer Science
COURSE = SEN 201

## 📌 Project Description
LibraryManagementSystem is a simple Python console-based application that allows users to add books, borrow books, return books, and view all books in the library. All book records are stored in a text file for persistence.

---

## 🚀 Features
- Add new books (title and author)
- Borrow available books
- Return borrowed books
- View all books with their status
- Persistent storage using `books.txt`
- Menu-driven interface

---

## Project Structure
LibraryManagementSystem/
│
├── main.py
├── library_manager.py
├── file_handler.py
└── README.md


## 🧠 SOFTWARE DEVELOPMENT LIFE CYCLE (SDLC)
1️⃣ Requirement Analysis
Functional Requirements

User can:
Add a new book (title, author)
Borrow a book
Return a book
View all available books

System should:
Store books persistently in a file

Non-Functional Requirements
Python 3
Console-based
Simple and user-friendly

2️⃣ System Design
Architecture

Modular Python application

Component Responsibilities

main.py = User interaction
expense_manager.py = Book logic
file_handler.py = File storage

3️⃣ Testing
| Scenario    | Expected Result            |
| ----------- | -------------------------- |
| Add book    | Book saved                 |
| Borrow book | Status becomes "Borrowed"  |
| Return book | Status becomes "Available" |
| Restart app | Books persist              |
