import sys

def library_book_details(book_id=None, title=None, author=None, year=None):
    """
    Returns a formatted string of book details.
    If any argument is None, prompt the user for input.
    """
    if book_id is None:
        book_id = input("Enter Book ID: ")
    if title is None:
        title = input("Enter Book Title: ")
    if author is None:
        author = input("Enter Author Name: ")
    if year is None:
        year = input("Enter Year of Publication: ")
    
    return f"Book ID: {book_id}\nBook Title: {title}\nAuthor Name: {author}\nYear of Publication: {year}"


if __name__ == "__main__":
    # Read arguments from command line
    args = sys.argv[1:]  # skip script name
    # Assign arguments if passed, else None
    book_id = args[0] if len(args) > 0 else None
    title = args[1] if len(args) > 1 else None
    author = args[2] if len(args) > 2 else None
    year = args[3] if len(args) > 3 else None

    print(library_book_details(book_id, title, author, year))
