from errors import LibraryError, LimitReachedError, NotAvailableError
from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def find(self, title):
        for item in self.items:
            if item.title == title:
                return item
        return None

    def lend(self, title, member):
        item = self.find(title)

        if item is None:
            raise LibraryError(f"No book called {title}")

        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.limit}"
            )

        if item.borrow() is False:
            raise NotAvailableError(
                f"{title} is not available"
            )

        member.record(item)

        return Loan(title, member.name, item.loan_days())

    def report(self):
        result = self.name + ":"
        for item in self.items:
            result += (
                f"\n- {item.describe()}, "
                f"{item.loan_days()} days"
            )
        return result

    def __len__(self):
        return len(self.items)

    def __contains__(self, title):
        return self.find(title) is not None

    def __iter__(self):
        return iter(self.items)