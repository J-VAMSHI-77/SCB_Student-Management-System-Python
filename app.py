from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("students.db")

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll_no TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                marks REAL NOT NULL CHECK(marks >= 0 AND marks <= 100)
            )
        """)

@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    with get_db() as db:
        if search:
            students = db.execute(
                "SELECT * FROM students WHERE name LIKE ? OR roll_no LIKE ? ORDER BY id DESC",
                (f"%{search}%", f"%{search}%")
            ).fetchall()
        else:
            students = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("index.html", students=students, search=search)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    roll_no = request.form.get("roll_no", "").strip()
    course = request.form.get("course", "").strip()
    try:
        marks = float(request.form.get("marks", ""))
        if not name or not roll_no or not course or not 0 <= marks <= 100:
            raise ValueError
        with get_db() as db:
            db.execute(
                "INSERT INTO students (name, roll_no, course, marks) VALUES (?, ?, ?, ?)",
                (name, roll_no, course, marks)
            )
        flash("Student added successfully.", "success")
    except sqlite3.IntegrityError:
        flash("That roll number already exists.", "error")
    except ValueError:
        flash("Enter valid details and marks between 0 and 100.", "error")
    return redirect(url_for("index"))

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_db() as db:
        db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    flash("Student record deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
