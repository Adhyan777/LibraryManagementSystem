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

def update_book():
    print("\n========== Update Book ==========")

    book_id = input("Enter Book ID to update: ")

    for book in books:
        if book.book_id == book_id:

            title = input("Enter New Title: ")
            if validate_title(title):
                book.title = title

            author = input("Enter New Author: ")
            if validate_author(author):
                book.author = author

            category = input("Enter New Category: ")
            if validate_category(category):
                book.category = category

            isbn = input("Enter New ISBN: ")
            if validate_isbn(isbn):
                book.isbn = isbn

            quantity = input("Enter New Quantity: ")
            if validate_quantity(quantity):
                difference = int(quantity) - book.quantity
                book.quantity = int(quantity)
                book.available_quantity += difference

            published_year = input("Enter New Published Year: ")
            if validate_published_year(published_year):
                book.published_year = int(published_year)

            save_books(books)

            print("\nBook updated successfully.")
            return

    print("Book not found.")

def delete_book():
    print("\n========== Delete Book ==========")

    book_id = input("Enter Book ID to delete: ")

    for book in books:
        if book.book_id == book_id:
            books.remove(book)
            save_books(books)
            print("\nBook deleted successfully.")
            return

    print("Book not found.")

def issue_book():
    print("\n========== Issue Book ==========")

    book_id = input("Enter Book ID: ")

    for book in books:
        if book.book_id == book_id:

            if book.available_quantity <= 0:
                print("Book is currently unavailable.")
                return

            book.available_quantity -= 1
            save_books(books)

            print("\nBook issued successfully.")
            return

    print("Book not found.")

def return_book():
    print("\n========== Return Book ==========")

    book_id = input("Enter Book ID: ")

    for book in books:
        if book.book_id == book_id:

            if book.available_quantity >= book.quantity:
                print("All book copies are already available.")
                return

            book.available_quantity += 1
            save_books(books)

            print("\nBook returned successfully.")
            return

    print("Book not found.")

def library_statistics():
    print("\n========== Library Statistics ==========")

    total_books = len(books)

    available_books = sum(
        1 for book in books if book.available_quantity > 0
    )

    issued_books = sum(
        book.quantity - book.available_quantity
        for book in books
    )

    print(f"Total Book Titles : {total_books}")
    print(f"Available Books   : {available_books}")
    print(f"Issued Books      : {issued_books}")