"""Gestion d'une bibliothèque."""


class Book:
    """Représente un livre."""

    def __init__(self, title, author, year):
        """Initialise le titre, l'auteur et l'année de publication."""
        self.title = title
        self.author = author
        self.year = year


class Library:
    """Représente une bibliothèque."""

    def __init__(self):
        self.books = []
        self.borrow_books = []

    def _find_book(self, books, book_title):
        """Retourne le livre portant ce titre, ou None."""
        for book in books:
            if book.title == book_title:
                return book
        return None

    def add_book(self, book):
        """Ajoute un livre à la bibliothèque."""
        self.books.append(book)

    def remove_book(self, book_title):
        """Supprime un livre disponible."""
        book = self._find_book(self.books, book_title)
        if book is None:
            print(f"'{book_title}' n'est pas disponible.")
            return
        self.books.remove(book)

    def borrow_book(self, book_title):
        """Emprunte un livre disponible."""
        book = self._find_book(self.books, book_title)
        if book is None:
            print(f"'{book_title}' n'est pas disponible.")
            return
        self.books.remove(book)
        self._borrowed_books.append(book)

    def return_book(self, book_title):
        """Rend un livre emprunté."""
        book = self._find_book(self._borrowed_books, book_title)
        if book is None:
            print(f"'{book_title}' n'a pas été emprunté.")
            return
        self._borrowed_books.remove(book)
        self.books.append(book)

    def available_books(self):
        """Retourne les titres des livres disponibles."""
        return [book.title for book in self.books]

    def borrowed_books(self):
        """Retourne les titres des livres empruntés."""
        return [book.title for book in self._borrowed_books]


library = Library()
library.add_book(Book("Dune", "Frank Herbert", 1965))
library.add_book(Book("Germinal", "Émile Zola", 1885))

library.borrow_book("Dune")
print("Disponibles :", library.available_books())  # ['Germinal']
print("Empruntés :", library.borrowed_books())     # ['Dune']

library.return_book("Dune")
print("Disponibles :", library.available_books())  # ['Germinal', 'Dune']
