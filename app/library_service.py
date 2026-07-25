from app.book import Book
from app.file_manager import load_books, save_books
from app.validator import *

books = load_books()

def add_book():
    print("\n========== Add Book ==========")

    book_id = input("Enter Book ID: ")

    if not validate_book_id(book_id):
        print("Invalid Book ID.")
        return

    for book in books:
        if book.book_id == book_id:
            print("Book ID already exists.")
            return

    title = input("Enter Title: ")
    if not validate_title(title):
        print("Invalid Title.")
        return

    author = input("Enter Author: ")
    if not validate_author(author):
        print("Invalid Author.")
        return

    category = input("Enter Category: ")
    if not validate_category(category):
        print("Invalid Category.")
        return

    isbn = input("Enter ISBN: ")
    if not validate_isbn(isbn):
        print("Invalid ISBN.")
        return

    quantity = input("Enter Quantity: ")
    if not validate_quantity(quantity):
        print("Invalid Quantity.")
        return

    published_year = input("Enter Published Year: ")
    if not validate_published_year(published_year):
        print("Invalid Published Year.")
        return

    book = Book(
        book_id,
        title,
        author,
        category,
        isbn,
        int(quantity),
        int(quantity),
        int(published_year)
    )

    books.append(book)

    save_books(books)

    print("\nBook added successfully.")

def view_books():
    print("\n========== Library Books ==========")

    if not books:
        print("No books available.")
        return

    for book in books:
        book.display()

def search_book():
    print("\n========== Search Book ==========")

    book_id = input("Enter Book ID to search: ")

    for book in books:
        if book.book_id == book_id:
            print("\nBook Found\n")
            book.display()
            return

    print("Book not found.")

