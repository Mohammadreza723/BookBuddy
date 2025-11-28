# 📚 BookBuddy – Python CLI Reading Tracker

BookBuddy is a **Python Command-Line Interface (CLI)** application that helps users manage their personal library, track reading progress, and log reading sessions.  
This project is designed as an educational exercise and demonstrates concepts such as **OOP, inheritance, polymorphism, file handling, decorators, logging, and layered architecture**.

---

## ✨ Features

- **Add new books** with full details (title, author, genre, total pages)
- **Log reading sessions** (pages read, date, optional notes)
- **Track progress** with automatic percentage calculation
- **Supports multiple book types** through inheritance:
  - 📘 Physical Book  
  - 📗 E-Book  
  - 🎧 Audiobook  
- **Export & import data** using JSON or Pickle
- **Clean and modular architecture**
- **Custom decorators, context managers, and logging**

---

## 🗂 Project Structure

```bash
bookbuddy/
├── models/                  # Core classes (Book, EBook, AudioBook, ReadingLog)
│   ├── book.py
│   ├── ebook.py
│   ├── audiobook.py
│   └── reading_log.py
│
├── services/                # Business logic
│   ├── reading_tracker.py
│   └── progress_manager.py
│
├── storage/                 # Data handling and export/import
│   ├── json_handler.py
│   ├── pickle_handler.py
│   └── data_exporter.py
│
├── utils/                   # Helpers (decorators, utilities)
│   └── decorators.py
│
├── config/                  # Logging configuration
│   └── logger.py
│
└── main.py                  # CLI application entry point
```

## 🚀 How to run

```
git clone https://github.com/USERNAME/BookBuddy.git
cd BookBuddy
python3 main.py
```