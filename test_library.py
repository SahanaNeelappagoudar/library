from library import library_book_details

def test_library_book_details_with_arguments():
    result = library_book_details("B001", "Python Programming", "John Doe", "2023")
    expected = "Book ID: B001\nBook Title: Python Programming\nAuthor Name: John Doe\nYear of Publication: 2023"
    assert result == expected
