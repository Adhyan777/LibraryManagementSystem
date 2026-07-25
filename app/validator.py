import re


def validate_book_id(book_id):
    return book_id.strip() != ""


def validate_title(title):
    return title.strip() != ""


def validate_author(author):
    return title_or_author(author)


def title_or_author(text):
    return len(text.strip()) > 0


def validate_category(category):
    return category.strip() != ""


def validate_isbn(isbn):
    return isbn.isdigit() and len(isbn) in [10, 13]


def validate_quantity(quantity):
    try:
        quantity = int(quantity)
        return quantity >= 1
    except ValueError:
        return False


def validate_published_year(year):
    try:
        year = int(year)
        return 1000 <= year <= 2100
    except ValueError:
        return False