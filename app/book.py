class Book:
    def __init__(
        self,
        book_id,
        title,
        author,
        category,
        isbn,
        quantity,
        available_quantity,
        published_year
    ):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.isbn = isbn
        self.quantity = quantity
        self.available_quantity = available_quantity
        self.published_year = published_year

    def display(self):
        print("-" * 60)
        print(f"Book ID            : {self.book_id}")
        print(f"Title              : {self.title}")
        print(f"Author             : {self.author}")
        print(f"Category           : {self.category}")
        print(f"ISBN               : {self.isbn}")
        print(f"Total Quantity     : {self.quantity}")
        print(f"Available Quantity : {self.available_quantity}")
        print(f"Published Year     : {self.published_year}")
        print("-" * 60)

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "isbn": self.isbn,
            "quantity": self.quantity,
            "available_quantity": self.available_quantity,
            "published_year": self.published_year
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["book_id"],
            data["title"],
            data["author"],
            data["category"],
            data["isbn"],
            data["quantity"],
            data["available_quantity"],
            data["published_year"]
        )