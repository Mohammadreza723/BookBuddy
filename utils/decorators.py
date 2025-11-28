import os
from colorama import Fore, Style
from typing import Literal

MenuType = Literal["main_menu", "add_book_menu", "view_all_books_menu", "log_reading_progress_menu", "view_reading_progress_menu", "export_book_data_menu"]


def menu(type: MenuType):
    match type:
        case "main_menu":
            def show_main_menu(func):
                def wrapper():
                    os.system("cls")
                    print("🖥️  " + Fore.GREEN +
                          "BookBuddy CLI Mockup" + Style.RESET_ALL)
                    print("📚  Welcome to BookBuddy!")
                    print(Fore.CYAN + "Track your reading, log progress, and manage your personal library.",
                          end="\n\n" + Style.RESET_ALL)
                    print(Fore.YELLOW + "Main Menu: " + Style.RESET_ALL)
                    print(Fore.BLUE + "1. " + Fore.YELLOW +
                          "Add a new book " + Style.RESET_ALL)
                    print(Fore.BLUE + "2. " + Fore.YELLOW +
                          "View all books " + Style.RESET_ALL)
                    print(Fore.BLUE + "3. " + Fore.YELLOW +
                          "Log reading progress " + Style.RESET_ALL)
                    print(Fore.BLUE + "4. " + Fore.YELLOW +
                          "View reading progress " + Style.RESET_ALL)
                    print(Fore.BLUE + "5. " + Fore.YELLOW +
                          "Export book data " + Style.RESET_ALL)
                    print(Fore.BLUE + "6. " + Fore.YELLOW +
                          "Import book data(" + Fore.RED + "not available" + Fore.BLUE + ") " + Style.RESET_ALL)
                    print(Fore.BLUE + "7. " + Fore.YELLOW +
                          "Exit" + Style.RESET_ALL, end="\n\n")
                    return func()
                return wrapper
            return show_main_menu
        case "add_book_menu":
            def show_add_book_menu(func):
                def wrapper():
                    os.system("cls")
                    print(Fore.CYAN + "📘  Add a New Book " +
                          Style.RESET_ALL, end="\n\n")
                    func()
                return wrapper
            return show_add_book_menu
        case "view_all_books_menu":
            def view_all_books_menu(func):
                def wrapper():
                    os.system("cls")
                    
                    message = (
                        "{:<8}{:<20}{:<20}{:<15}{:<10}{:<15}".format(
                            "Number", "Title", "Author", "Genre", "Pages", "Date Added"
                        )
                    )
                    
                    print(Fore.BLUE + message + Style.RESET_ALL)
                    print(Fore.RED + "-" * 90 + Style.RESET_ALL)
                    func()
                return wrapper
            return view_all_books_menu
        case "log_reading_progress_menu":
            def log_reading_progress_menu(func):
                def wrapper():
                    os.system("cls")
                    func()
                return wrapper
            return log_reading_progress_menu
        case "view_reading_progress_menu":
            def view_reading_progress_menu(func):
                def wrapper():
                    os.system("cls")
                    func()
                return wrapper
            return view_reading_progress_menu
        case "export_book_data_menu":
            def export_book_data_menu(func):
                def wrapper():
                    os.system("cls")
                    func()
                return wrapper
            return export_book_data_menu
