
class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True


class Member:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def borrow_book(self, member, book):

        if member not in self.members:
            print("Member not found")

        elif book not in self.books:
            print("Book not found")

        elif book.available:
            book.available = False
            member.borrowed_books.append(book)
            print("Book borrowed successfully")

        else:
            print("Book is not available")

    def return_book(self, member, book):

        if book in member.borrowed_books:
            member.borrowed_books.remove(book)
            book.available = True
            print("Book returned successfully")

        else:
            print("This member did not borrow this book")

    def display_books(self):
        print("Available Books:")

        for book in self.books:
            if book.available:
                print(book.title, "-", book.author)


# Create objects
library = Library()

b1 = Book("Python Basics", "John", "ISBN001")
b2 = Book("OOP Programming", "David", "ISBN002")

m1 = Member("Dara", "M001")

# Add books and members
library.add_book(b1)
library.add_book(b2)
library.add_member(m1)

# Borrow book
library.borrow_book(m1, b1)

# Display available books
library.display_books()

# Return book
library.return_book(m1, b1)

# Display again
library.display_books()
