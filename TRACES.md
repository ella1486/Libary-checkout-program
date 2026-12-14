
# LIBRARY SYSTEM - TRACE DOCUMENTATION

## Trace 1: Checkout and Return

We will trace two Book objects and one Member object.

### Initial objects

Book 1:
- title = "Things Fall Apart"
- author = "Chinua Achebe"
- _is_checked_out = False

Book 2:
- title = "Purple Hibiscus"
- author = "Chimamanda Ngozi Adichie"
- _is_checked_out = False

Member 1:
- name = "Muna"
- _borrowed_books = []

### Step 1: Muna checks out Book 1

Operation:
library.checkout_book(member1, "Things Fall Apart")

Attribute changes:

Book 1:
- _is_checked_out changes from False to True.

Book 2:
- _is_checked_out remains False.

Member 1:
- _borrowed_books changes from [] to [Book 1].

### Step 2: Muna returns Book 1

Operation:
library.return_book(member1, "Things Fall Apart")

Attribute changes:

Book 1:
- _is_checked_out changes from True to False.

Book 2:
- _is_checked_out remains False.

Member 1:
- _borrowed_books changes from [Book 1] to [].

### Final state

Book 1: Available
Book 2: Available
Member 1: No borrowed books.

---

## Trace 2: List Comprehension

Suppose the library contains three books:

1. Things Fall Apart - Available
2. Purple Hibiscus - Checked out
3. The River Between - Available

The list comprehension is:

available_books = [
    book for book in library._books
    if not book._is_checked_out
]

### Evaluation

Book 1:
- _is_checked_out = False
- Included in available_books.

Book 2:
- _is_checked_out = True
- Not included in available_books.

Book 3:
- _is_checked_out = False
- Included in available_books.

### Final comprehension result

available_books = [
    Things Fall Apart,
    The River Between
]

Only books that are not checked out appear in the result.
