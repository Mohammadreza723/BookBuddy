from colorama import Fore, Style
from utils.decorators import menu
from models.book import Book
from storage.data_exporter import BookExporter
from datetime import date
from typing import Literal, List
import threading
import time
import math
import os

books: List[Book] = []

@menu("main_menu")
def get_command():
    cmd = input(Fore.CYAN + "Enter your choice (1-7): " + Style.RESET_ALL)
    return cmd

@menu("add_book_menu")
def add_new_book():
    title = input(Fore.GREEN + "Enter book title: " + Style.RESET_ALL)
    author = input(Fore.GREEN + "Enter author name: " + Style.RESET_ALL)
    genre = input(Fore.GREEN + "Enter genre: " + Style.RESET_ALL)
    pages = input(Fore.GREEN + "Enter total pages: " + Style.RESET_ALL)
    date_added = date.today()
    
    new_book = Book(title=title, author=author, genre=genre, pages=pages, date_added=date_added)
    
    print(f"✅  Book '{title}' added successfully! ")
    print(Fore.RED + "Returning to main menu..." + Style.RESET_ALL)
    time.sleep(1)

@menu("view_all_books_menu")
def view_all_books():
    books = Book.get_all_books()
    for i, book in enumerate(books):
        print(Fore.CYAN + "{:<8}{:<20}{:<20}{:<15}{:<10}{:<15}".format(
            i,
            book["title"],
            book["author"],
            book["genre"],
            book["pages"],
            book["date_added"]
        ) + Style.RESET_ALL, end="\n\n")

    input("\nPress Enter to return to main menu: ")

@menu("view_reading_progress_menu")
def view_reading_progress():
    if len(threading.enumerate()) == 1:
        print(Fore.RED + "No progress!!!" + Style.RESET_ALL, end="\n\n")
        print(Fore.CYAN + "Returning to main menu" + Style.RESET_ALL, end="")
        for _ in range(3):
            print(".", end="")
            time.sleep(1)
        return
    
    for i, t in enumerate(threading.enumerate()):
        if t.name == "MainThread":
            continue
        else:            
            print(Fore.CYAN + f"Reading {i}: {Fore.YELLOW + t.name}" + Style.RESET_ALL)
            book_pages_read = int(Book.get_book(book_title=t.name)["pages_read"])
            book_pages = int(Book.get_book(book_title=t.name)["pages"])
            progress = math.floor(book_pages_read/book_pages * 100)
            print("[", end="")
            for _ in range(progress):
                print("*", end="")
            for _ in range(100-progress):
                print("-", end="")
            print(f"] - {progress}%", end="")
            time.sleep(1)
            
    input("\nPress Enter to return to main menu: ")

@menu("export_book_data_menu")
def export_book_data():
    exporter = BookExporter()
    print("which format do you want to export?")
    
    print(Fore.BLUE + "1. " + Fore.YELLOW + "json" + Style.RESET_ALL)
    print(Fore.BLUE + "2. " + Fore.YELLOW + "txt" + Style.RESET_ALL)
    print(Fore.BLUE + "3. " + Fore.YELLOW + "yaml" + Style.RESET_ALL)
    print(Fore.BLUE + "4. " + Fore.YELLOW + "md" + Style.RESET_ALL)
    print(Fore.BLUE + "5. " + Fore.YELLOW + "html" + Style.RESET_ALL)
    
    option: Literal["1", "2", "3", "4", "5"] = input("Enter your choice (1-5): ")
    file_name = input("please enter file name: ")
    match option:
        case "1":
            exporter.to_json(file_name)
        case "2":
            exporter.to_txt(file_name)
        case "3":
            exporter.to_yaml(file_name)
        case "4":
            exporter.to_markdown(file_name)
        case "5":
            exporter.to_html(file_name)
    print(Fore.YELLOW + "Returning to main menu" + Style.RESET_ALL, end="")
    for _ in range(3):
        print(".", end="")
        time.sleep(1)


def import_book_data(arg):
    ...

def start_reading(book_name):
    selected_book = [b for b in books if b.title == book_name][0]
    selected_book.start_reading_book()

def stop_reading(book_name):
    pass

@menu("log_reading_progress_menu")
def reading_menu():
    print(Fore.BLUE + "1." + Fore.YELLOW + " start reading" + Style.RESET_ALL)
    print(Fore.BLUE + "2." + Fore.YELLOW + " stop reading" + Style.RESET_ALL)
    print(Fore.BLUE + "3." + Fore.YELLOW + " back" + Style.RESET_ALL, end="\n\n")
    
    option: Literal["1", "2", "3"] = input(Fore.CYAN + "Enter your choice (1-3): " + Style.RESET_ALL)
    
    if option not in ("1", "2", "3"):
        print(Fore.RED + "Invalid choice!" + Style.RESET_ALL)
        print("Returning to main menu", end="")
        for _ in range(3):
            print(".", end="")
            time.sleep(1)
        return
    elif option == "3":
        return
    
    match option:
        case "1":
            book_name = input("please enter name of the book you want to start reading: ")
            start_reading(book_name)
        case "2":
            book_name = input("please enter name of the book you want to start reading: ")
            stop_reading(book_name)

def main():
    global books
    dict_books = Book.get_all_books()
    for book in dict_books:
        book: Book
        new_book = Book(author=book["author"], title=book["title"], date_added=date.fromisoformat(book["date_added"]), genre=book["genre"], pages=book["pages"], pages_read=book["pages_read"])
        books.append(new_book)
    status: bool = True
    while status:
        command: str = get_command()
        try:
            match command:
                case "1":
                    add_new_book()
                case "2":
                    view_all_books()
                case "3":
                    reading_menu()
                case "4":
                    view_reading_progress()
                case "5":
                    export_book_data()
                case "6":
                    ...
                case "7":
                    print("Good bye :)")
                    status = False
        except:
            raise Exception("please enter the correct number/command!!!")

if __name__ == "__main__":
    main()