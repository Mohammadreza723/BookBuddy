import os
import json


class LibraryHandler():
    def __init__(self, db_path):
        self._database = db_path

        if not os.path.exists(self._database):
            with open(self._database, "w", encoding="utf-8") as f:
                json.dump({"books": []}, f, indent=4)

    def _read_db(self):
        with open(self._database, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_db(self, data):
        with open(self._database, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # read data
    def extract_books(self):
        """ extract all books from json database """
        data = self._read_db()
        books = data.get("books", [])

        return [b for b in books]

    def extract_book(self, title):
        """ extract one book from json database """
        try:
            books = [book.title == title for book in self.extract_books()]
            return books[0]
        except:
            try:
                books = [book for book in self.extract_books() if book["title"] == title]
                return books[0]
            except:
                raise Exception("please enter the correct book title")


    # push
    def add_book(self, book):
        """ push new book to end of the book list in database """
        data = self._read_db()

        for b in data["books"]:
            if b["title"].lower() == book.title.lower():
                print(f"Book '{book.title}' already exists!")
                return False 


        data["books"].append({
            "title": book.title,
            "author": book.author,
            "genre": book.genre,
            "pages": book.pages,
            "date_added": book.date_added,
            "pages_read": book.pages_read,
        })

        self._write_db(data)

    # remove

    def remove_book(self, title):
        """ remove one book from json database """
        data = self._read_db()
        before_count = len(data["books"])

        data["books"] = [
            b for b in data["books"]
            if b["title"].lower() != title.lower()
        ]

        self._write_db(data)
        return before_count != len(data["books"])

    def remove_all_books(self):
        """ remove all of books """
        self._write_db({"books": []})

    # update
    def update_book(self, title, **kwargs):
        """ update the information of a book """
        data = self._read_db()

        for b in data["books"]:
            if b["title"].lower() == title.lower():
                for key, value in kwargs.items():
                    if key in b:
                        b[key] = value
                self._write_db(data)
                return True

        return False
