import sys

def format_book_details(book_id, title, author, year):
    """
    Returns a formatted string containing library book details.
    """
    return (
        f"Book ID: {book_id}\n"
        f"Book Title: {title}\n"
        f"Author Name: {author}\n"
        f"Year of Publication: {year}"
    )

def get_book_details():
    """
    Determines whether to use command-line arguments or interactive input.
    """
    if len(sys.argv) == 5:
        # Take details from command-line arguments
        book_id = sys.argv[1]
        title = sys.argv[2]
        author = sys.argv[3]
        year = sys.argv[4]
    else:
        # Take details from user input
        print("Enter Library Book Details:")
        book_id = input("Book ID: ")
        title = input("Book Title: ")
        author = input("Author Name: ")
        year = input("Year of Publication: ")

    return book_id, title, author, year

def main():
    book_id, title, author, year = get_book_details()
    formatted_details = format_book_details(book_id, title, author, year)
    print("\nFormatted Book Details:")
    print(formatted_details)

if __name__ == "__main__":
    main()
