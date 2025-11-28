from storage.json_handler import LibraryHandler
from datetime import date
from colorama import Fore, Style
import threading
import os
import time

class Book():
    _base_dir = os.path.dirname(os.path.realpath(__file__))
    _db_path = os.path.join(_base_dir, "..", "db", "book_db.json")
    _library_db = LibraryHandler(_db_path)

    @staticmethod
    def exists(title: str):
        books = Book._library_db.extract_books()
        return any(b["title"].lower() == title.lower() for b in books)


    def __init__(self, title=None, author=None, genre=None, pages=None, date_added:date=None, pages_read=0):
        if title:
            self._title = title
        else:
            self._title = "Unknown"

        if author:
            self._author = author
        else:
            self._author = "Unknown"

        if genre:
            self._genre = genre
        else:
            self._genre = "Unknown"

        if pages:
            self._pages = pages
        else:
            self._pages = "Unknown"

        if date_added:
            self._date_added = date_added.isoformat()
        else:
            self._date_added = "Unknown"

        if pages_read:
            self._pages_read = pages_read
        else:
            self._pages_read = 0

        if title and Book.exists(title):
            pass
        else:
            Book._library_db.add_book(book=self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        self._author = value

    @property
    def genre(self):
        return self._genre

    @genre.setter
    def genre(self, value):
        self._genre = value

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        self._pages = value

    @property
    def date_added(self):
        return self._date_added
    
    @property
    def pages_read(self):
        return self._pages_read

    @date_added.setter
    def date_added(self, value):
        self._date_added = value

    def get_all_books():
        books = Book._library_db.extract_books()
        return books
    
    @classmethod
    def get_book(cls, book_title):
        book = Book._library_db.extract_book(title=book_title)
        return book
    
    def read_book(self, up_to_page):
        if self.pages < up_to_page:
            raise Exception("The pages you read is more than book pages :|")
        else:
            self._pages_read = up_to_page
    
    def start(self):
        while int(self.pages) > int(self.pages_read):
            time.sleep(2)
            self._pages_read += 1
            self._library_db.update_book(self.title, pages_read=self._pages_read)
        
        print(Fore.GREEN + f"\n\nReading book {self.title}, finished!!!" + Style.RESET_ALL, end="\n\n")
    
    def start_reading_book(self):
        new_thread = threading.Thread(target=self.start, daemon=True, name=self._title)
        new_thread.start()
        
        if self.pages == self.pages_read:
            pass
