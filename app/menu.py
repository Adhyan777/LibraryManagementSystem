from app.library_service import (
    add_book,
    view_books,
    search_book,
    update_book,
    delete_book,
    issue_book,
    return_book,
    library_statistics
)


def show_menu():
    while True:
        print("\n" + "=" * 50)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Issue Book")
        print("7. Return Book")
        print("8. Library Statistics")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "6":
            issue_book()

        elif choice == "7":
            return_book()

        elif choice == "8":
            library_statistics()

        elif choice == "9":
            print("\nThank you for using Library Management System.")
            break

        else:
            print("\nInvalid choice. Please try again.")