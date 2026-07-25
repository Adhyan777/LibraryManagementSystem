import json
import os

from app.book import Book

FILE_PATH = "data/books.json"


def load_books():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
            return [Book.from_dict(book) for book in data]
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_books(books):
    with open(FILE_PATH, "w") as file:
        json.dump(
            [book.to_dict() for book in books],
            file,
            indent=4
        )