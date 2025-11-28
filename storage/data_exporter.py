import json
import csv
import os
from pathlib import Path
from typing import List, Dict

try:
    import yaml
except ImportError:
    yaml = None


class BookExporter:
    def __init__(self, input_json: str = None):
        if input_json:
            self.input_json = Path(input_json)
        else:
            _base_dir = os.path.dirname(os.path.realpath(__file__))
            self.input_json = Path(_base_dir) / ".." / "db" / "book_db.json"

        if not self.input_json.exists():
            raise FileNotFoundError(f"File not found: {self.input_json}")

        with open(self.input_json, "r", encoding="utf-8") as f:
            self.data = json.load(f)

        self.books: List[Dict] = self.data.get("books", [])

        # مسیر ذخیره پایین‌تر از قبل: یک سطح بالاتر از فایل فعلی
        self.root_dir = Path(__file__).resolve().parents[1]
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def _get_path(self, base_name: str, default_ext: str):
        """
        Generate a path in root dir.
        If file exists, add _0, _1, ... to avoid overwrite.
        """
        base_name = Path(base_name).stem  # remove any existing suffix
        ext = default_ext if default_ext.startswith('.') else f".{default_ext}"
        counter = 0
        path = self.root_dir / f"{base_name}{ext}"
        while path.exists():
            path = self.root_dir / f"{base_name}_{counter}{ext}"
            counter += 1
        return path

    def to_json(self, filename: str = "exported_data.json"):
        path = self._get_path(filename, "json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"books": self.books}, f, indent=4)
        print(f"✅ Exported to JSON: {path}")

    def to_txt(self, filename: str = "exported_data.txt"):
        path = self._get_path(filename, "txt")
        with open(path, "w", encoding="utf-8") as f:
            for b in self.books:
                f.write(f"Title: {b['title']}\n")
                f.write(f"Author: {b['author']}\n")
                f.write(f"Genre: {b['genre']}\n")
                f.write(f"Pages: {b['pages']}\n")
                f.write(f"Date Added: {b['date_added']}\n")
                f.write("-" * 40 + "\n")
        print(f"✅ Exported to TXT: {path}")

    def to_yaml(self, filename: str = "exported_data.yaml"):
        if not yaml:
            print("⚠ PyYAML not installed. Run: pip install pyyaml")
            return
        path = self._get_path(filename, "yaml")
        with open(path, "w", encoding="utf-8") as f:
            yaml.dump({"books": self.books}, f, allow_unicode=True)
        print(f"✅ Exported to YAML: {path}")

    def to_markdown(self, filename: str = "exported_data.md"):
        path = self._get_path(filename, "md")
        with open(path, "w", encoding="utf-8") as f:
            f.write("| Title | Author | Genre | Pages | Date Added |\n")
            f.write("|-------|--------|-------|-------|------------|\n")
            for b in self.books:
                f.write(
                    f"| {b['title']} | {b['author']} | {b['genre']} | {b['pages']} | {b['date_added']} |\n")
        print(f"✅ Exported to Markdown: {path}")

    def to_html(self, filename: str = "exported_data.html"):
        path = self._get_path(filename, "html")
        with open(path, "w", encoding="utf-8") as f:
            f.write("<table border='1'>\n")
            f.write(
                "<tr><th>Title</th><th>Author</th><th>Genre</th><th>Pages</th><th>Date Added</th></tr>\n")
            for b in self.books:
                f.write(
                    f"<tr><td>{b['title']}</td><td>{b['author']}</td><td>{b['genre']}</td><td>{b['pages']}</td><td>{b['date_added']}</td></tr>\n")
            f.write("</table>")
        print(f"✅ Exported to HTML: {path}")
