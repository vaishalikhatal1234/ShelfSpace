class BookRepository:
    def __init__(self):
        self.data = {}

    def add(self, copy):
        self.data[copy.copy_id] = copy

    def get(self, copy_id):
        return self.data.get(copy_id)

    def list(self):
        return list(self.data.values())


class LoanRepository:
    def __init__(self):
        self.data = {}

    def add(self, loan):
        self.data[loan.loan_id] = loan

    def get(self, loan_id):
        return self.data.get(loan_id)

    def list(self):
        return list(self.data.values())
