from library import format_book_details

def test_format_book_details():
    result = format_book_details(
        book_id="102",
        title="To Kill a Mockingbird",
        author="Harper Lee",
        year="1960"
    )

    expected_output = (
        "Book ID: 102\n"
        "Book Title: To Kill a Mockingbird\n"
        "Author Name: Harper Lee\n"
        "Year of Publication: 1960"
    )

    assert result == expected_output
