library_books = [{"title": "Diary of A Wimpy Kid Book 1", "author": "Jeff Kiney", "published": "2007-04-01", "isbn": "9780810993136"},
                 {"title": "Super Bus 1", "author": "Maria Jose Lobo & Pepita Subira", "published": "1999-2-1", "isbn": "9780333755440"}]

def add_book():
    title = input("Enter the book title: ")
    author = input("Enter the book author: ")
    published = input("Enter the date of published: ")
    isbn = input("Enter the ISBN number: ")
    book = {"title": title, "author": author, "published": published, "isbn": isbn}
    library_books.append(book)
    print(f"Book {title} added successfully!\n")
    return

def view_books():
    if not library_books:
        print("No books available to view.\n")
        return
    for book in library_books:
        print(f"Title: {book['title']}, Author: {book['author']}, Published: {book['published']}, ISBN: {book['isbn']}")
    print()

def search_books():
    search_title = input("Enter the book title to search: ").lower()
    found = False
    for book in library_books:
        if book['title'].lower() == search_title:
            print(f"Book found: {book}\n")
            found = True
    if not found:
        print("No matching books found.\n")

def delete_book():
    delete_title = input("Enter the book title to delete: ").lower()
    for book in library_books:
        if book['title'].lower() == delete_title:
            library_books.remove(book)
            print(f"Book deleted: {book}\n")
            return
    print("No matching books found.\n")

def update_book():
    update_title = input("Enter the book title to update: ").lower()
    for book in library_books:
        if book['title'].lower() == update_title:
            print("Book found!")
            new_title = input("Enter the new title: ")
            new_author = input("Enter the new author: ")
            new_published = input("Enter the new published date: ")
            new_isbn = input("Enter the new ISBN number: ")
            book['title'] = new_title
            book['author'] = new_author
            book['published'] = new_published
            book['isbn'] = new_isbn
            print(f"Book updated: {book}\n")
            return
    print("No matching books found.\n")

def menu():
    while True:
        print("Welcome to the Library Management System")
        print("Choose an option:")
        print("1. Add a book")
        print("2. View all books")
        print("3. Search for a book")
        print("4. Delete a book")
        print("5. Update a book")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_books()
        elif choice == '4':
            delete_book()
        elif choice == '5':
            update_book()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

menu()