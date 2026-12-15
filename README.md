# Student Management System (Python)

A small Flask web app for adding, viewing, searching and deleting student records. SQLite stores records locally.

## Features
- Add student name, roll number, course and marks
- Search by name or roll number
- Delete records
- Validate marks from 0 to 100 and prevent duplicate roll numbers

## Requirements
- Python 3.9+
- pip

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

The `students.db` database is created automatically on first run and is excluded from Git.

## Project structure
```text
app.py
requirements.txt
templates/index.html
static/style.css
```

## Future improvements
Add edit functionality, login, CSV export and pagination.

**Note:** This is an educational demo. Do not use it to store sensitive real student information.
