from datetime import date, timedelta
from uuid import uuid4
from models import Loan

class NoCopyAvailableError(Exception):
    pass

class LoanNotFoundError(Exception):
    pass

class AlreadyReturnedError(Exception):
    pass


class LibraryService:
    def __init__(self, books, loans):
        self.books = books
        self.loans = loans

    def checkout(self, isbn, borrower_name):
        for copy in self.books.list():
            if copy.book.isbn == isbn and copy.is_available:
                copy.is_available = False

                loan = Loan(
                    str(uuid4()),
                    copy,
                    borrower_name,
                    date.today() + timedelta(days=14)
                )

                self.loans.add(loan)
                return loan

        raise NoCopyAvailableError("No copy available")

    def return_copy(self, loan_id):
        loan = self.loans.get(loan_id)

        if loan is None:
            raise LoanNotFoundError("Loan not found")

        if loan.returned:
            raise AlreadyReturnedError("Already returned")

        loan.returned = True
        loan.copy.is_available = True
        return loan
