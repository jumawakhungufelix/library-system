# Library Management System

A simple command-line library management program written in Python. It lets you add, view, update and delete books, and keep track of books that have been borrowed and returned. Books are managed through a `Library` class and a text menu.

## Features

- View all books and all currently borrowed books in formatted tables
- Add books (with title, ISBN and quantity); adding an existing book increases its quantity
- Update a book's title, ISBN and quantity
- Delete a book by ISBN
- Borrow copies of a book against a borrower ID
- Return borrowed books

## Requirements

- Python 3.12 or newer (the code uses nested quotes inside an f-string, which older versions do not allow)
- [`tabulate`](https://pypi.org/project/tabulate/)

## Installation

```bash
pip install tabulate
```

## Running the program

Save the script (for example as `library.py`) and run:

```bash
python library.py
```

You will see this menu:

```
===========================
 Library Management System
    Select option
1. View Books
2. Add Book
3. Delete Book
4. Update Book
5. Borrow Book
6. Return Book
7. Exit
```

Type the number of an option and press Enter.

## Usage

| Option | What it does | What you enter |
|--------|--------------|----------------|
| 1. View Books | Prints a table of books and a table of borrowed books | Nothing |
| 2. Add Book | Adds a book, or increases the quantity if the same ISBN and title already exist | ISBN (1 to 4 characters), title, quantity (a whole number). Then `1` to add another or `2` to return to the menu |
| 3. Delete Book | Removes the book with that ISBN | ISBN |
| 4. Update Book | Replaces a book's details | Existing ISBN, then the new title, new ISBN and new quantity |
| 5. Borrow Book | Reduces the book's quantity and records the loan | ISBN, number of copies, borrower ID |
| 6. Return Book | Adds the borrowed copies back and removes the loan record | ISBN, borrower ID |
| 7. Exit | Closes the program | Nothing |

### Example session

```
Enter Option : 2
Enter ISBN : 101
Enter title: Python Basics
Enter quantity: 5
Enter 1 to continue and 2 to exit: 2

Enter Option : 5
Enter ISBN number: 101
Enter number of copies To borrow: 2
Enter ID: S001
```

## How it works

Each book is stored as a dictionary:

```python
{'title': 'Python Basics', 'ISBN': '101', 'qty': 5}
```

Each loan is stored as a dictionary:

```python
{'id': 'S001', 'b_title': 'Python Basics', 'b_ISBN': '101', 'b_copies': 2}
```

The `Library` class holds two lists, `books` and `borrowed_books`, and has one method per menu option: `add_book`, `update_book`, `delete`, `borrow`, `return_borrwed` and `view_books`. The menu loop at the bottom of the script reads the user's choice, asks for the needed details and calls the matching method. Invalid input is caught and reported with an error message.

## Known limitations

These are known issues in the current version and are planned to be fixed:

- **Data is not saved.** Everything is kept in memory and lost when the program closes. The `books.json` file name and the `json` import are present but not used yet.
- **`borrow` raises an error after a successful borrow.** The confirmation message refers to a `title` variable that is never defined, so you see an error even though the loan was recorded.
- **Quantity can become text.** When the last copy is borrowed, the quantity is replaced with the text `'Borrowed zero remainig'`. Updating a book also stores the quantity as text. Later borrow or return operations on that book then fail.
- **ISBN matching is inconsistent.** Adding and updating match by substring (ISBN `12` matches `123`), while delete, borrow and return match the exact value.
- **List items are removed while looping** in `delete` and `return_borrwed`, which can skip entries.
- **Return always reports success**, even if no matching loan was found.
- **ISBN length is limited to 1 to 4 characters** when adding a book, which is shorter than a real ISBN.

## Planned improvements

- Save and load books from `books.json`
- Keep quantity as an integer and use a separate check for "out of stock"
- Store books in a dictionary keyed by ISBN
- Separate the logic from `input()` and `print()` so the class can be reused (for example, in a graphical interface)
- Fix the issues listed above