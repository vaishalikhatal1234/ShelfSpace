from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from models import Book, Copy
from store import BookRepository, LoanRepository
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError,
    AlreadyReturnedError
)

app = FastAPI(title="ShelfSpace API")

books = [
    Book("Python Basics", "John", "101"),
    Book("Java Programming", "James", "102"),
    Book("Data Structures", "Mark", "103"),
    Book("Database Systems", "David", "104"),
    Book("Web Development", "Peter", "105"),
    Book("Computer Networks", "Smith", "106"),
    Book("Operating Systems", "Andrew", "107"),
    Book("Machine Learning", "Tom", "108"),
    Book("Artificial Intelligence", "Alan", "109"),
    Book("C Programming", "Dennis", "110"),
    Book("C++ Programming", "Bjarne", "111"),
    Book("Python Advanced", "John", "112"),
    Book("Software Engineering", "Roger", "113"),
    Book("Cloud Computing", "Raj", "114"),
    Book("Cyber Security", "Kevin", "115"),
    Book("Data Science", "Robert", "116"),
    Book("HTML and CSS", "William", "117"),
    Book("JavaScript", "Brendan", "118"),
    Book("Computer Graphics", "Donald", "119"),
    Book("Algorithms", "Thomas", "120")
]

book_repo = BookRepository()
loan_repo = LoanRepository()

for i, book in enumerate(books):
    book_repo.add(Copy(str(i + 1), book))

service = LibraryService(book_repo, loan_repo)


class CheckoutRequest(BaseModel):
    isbn: str
    borrower_name: str


@app.get("/")
def home():
    return {"message": "Welcome to ShelfSpace API"}


@app.get("/books")
def get_books():
    return books


@app.get("/books/search")
def search_books(q: str):
    if not q.strip():
        raise HTTPException(400, "Search query is required")

    return service.search_books(q)


@app.post("/checkout")
def checkout(data: CheckoutRequest):
    try:
        loan = service.checkout(data.isbn, data.borrower_name)
        return loan
    except NoCopyAvailableError as e:
        raise HTTPException(404, str(e))


@app.post("/return/{loan_id}")
def return_book(loan_id: str):
    try:
        return service.return_copy(loan_id)
    except LoanNotFoundError as e:
        raise HTTPException(404, str(e))
    except AlreadyReturnedError as e:
        raise HTTPException(400, str(e))


@app.get("/loans/{loan_id}")
def get_loan(loan_id: str):
    loan = loan_repo.get(loan_id)

    if loan is None:
        raise HTTPException(404, "Loan not found")

    return loan
