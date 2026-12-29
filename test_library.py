import pytest
from models import Book, Copy
from store import BookRepository, LoanRepository
from library_service import *

def setup_library():
    books = BookRepository()
    loans = LoanRepository()

    book = Book("Python", "James", "101")
    books.add(Copy("1", book))

    return LibraryService(books, loans)


def test_checkout():
    service = setup_library()
    loan = service.checkout("101", "Student")
    assert loan.borrower_name == "Student"


def test_no_copy():
    service = setup_library()
    service.checkout("101", "Student")

    with pytest.raises(NoCopyAvailableError):
        service.checkout("101", "Student2")


def test_return():
    service = setup_library()
    loan = service.checkout("101", "Student")
    service.return_copy(loan.loan_id)

    assert loan.returned is True


def test_double_return():
    service = setup_library()
    loan = service.checkout("101", "Student")
    service.return_copy(loan.loan_id)

    with pytest.raises(AlreadyReturnedError):
        service.return_copy(loan.loan_id)


def test_wrong_id():
    service = setup_library()

    with pytest.raises(LoanNotFoundError):
        service.return_copy("999")
