from book import Book

book = Book("Fluent Python", "Luciano Ramalho", 3)

book.borrow()
print(book.describe())

book.borrow()
print(book.describe())
      