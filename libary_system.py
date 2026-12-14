
# ==================================
# LIBRARY MANAGEMENT SYSTEM
# ==================================

# PART 1: BOOK CLASS

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._is_checked_out = False

    def check_out(self):
        if not self._is_checked_out:
            self._is_checked_out = True
            print(f"{self.title} has been checked out.")
        else:
            print(f"Sorry, {self.title} is already checked out.")

    def return_book(self):
        if self._is_checked_out:
            self._is_checked_out = False
            print(f"{self.title} has been returned.")
        else:
            print(f"{self.title} was not checked out.")

    def __str__(self):
        status = "Checked out" if self._is_checked_out else "Available"
        return f"{self.title} by {self.author} - {status}"


# ==================================
# PART 2: MEMBER CLASS
# ==================================

class Member:
    def __init__(self, name):
        self.name = name
        self._borrowed_books = []


# ==================================
# PART 3: LIBRARY CLASS
# ==================================

class Library:
    def __init__(self):
        self._books = []
        self._members = []

    def add_book(self, book):
        self._books.append(book)
        print(f"{book.title} added to the library.")

    def add_member(self, member):
        self._members.append(member)
        print(f"{member.name} registered successfully.")

    def checkout_book(self, member, title):
        if member not in self._members:
            print("This member is not registered.")
            return

        for book in self._books:
            if book.title == title:
                if book._is_checked_out:
                    print(f"Sorry, {title} is already checked out.")
                    return

                book.check_out()
                member._borrowed_books.append(book)
                return

        print(f"Sorry, {title} was not found in the library.")

    def return_book(self, member, title):
        if member not in self._members:
            print("This member is not registered.")
            return

        for book in member._borrowed_books:
            if book.title == title:
                book.return_book()
                member._borrowed_books.remove(book)
                return

        print(f"{member.name} has not borrowed {title}.")

    def print_available_books(self):
        available_books = [
            book for book in self._books
            if not book._is_checked_out
        ]

        print("\n--- AVAILABLE BOOKS ---")

        if available_books:
            for book in available_books:
                print(book)
        else:
            print("There are no available books.")


# ==================================
# PART 4: MAIN FUNCTION
# ==================================

def main():

    # Create the library
    library = Library()

    # Create three books
    book1 = Book("Things Fall Apart", "Chinua Achebe")
    book2 = Book("Purple Hibiscus", "Chimamanda Ngozi Adichie")
    book3 = Book("The River Between", "Ngugi wa Thiong'o")

    # Create two members
    member1 = Member("Muna")
    member2 = Member("Sarah")

    # Add books
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    # Register members
    library.add_member(member1)
    library.add_member(member2)

    # Display available books
    library.print_available_books()

    print("\n--- SUCCESSFUL CHECKOUT ---")
    library.checkout_book(member1, "Things Fall Apart")

    print("\n--- ATTEMPTED SECOND CHECKOUT ---")
    library.checkout_book(member2, "Things Fall Apart")

    print("\n--- RETURN BOOK ---")
    library.return_book(member1, "Things Fall Apart")

    print("\n--- AVAILABLE BOOKS AFTER RETURN ---")
    library.print_available_books()


# Run the program
if __name__ == "__main__":
    main()
