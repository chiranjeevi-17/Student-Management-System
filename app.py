
from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3
from pathlib import Path
from contextlib import contextmanager

app = Flask(__name__)
DATABASE = Path(__file__).with_name("students.db")


@contextmanager
def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with connect_db() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    with connect_db() as con:
        students = con.execute(
            "SELECT id, name, course FROM students ORDER BY id"
        ).fetchall()
    return render_template("index.html", students=students)


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        course = request.form.get("course", "").strip()
        if name and course:
            with connect_db() as con:
                con.execute(
                    "INSERT INTO students (name, course) VALUES (?, ?)",
                    (name, course)
                )
            return redirect(url_for("home"))
    return render_template("add_student.html")


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    with connect_db() as con:
        student = con.execute(
            "SELECT id, name, course FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if student is None:
            abort(404)

        if request.method == "POST":
            name = request.form.get("name", "").strip()
            course = request.form.get("course", "").strip()
            if name and course:
                con.execute(
                    "UPDATE students SET name = ?, course = ? WHERE id = ?",
                    (name, course, student_id)
                )
                return redirect(url_for("home"))

    return render_template("edit_student.html", student=student)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with connect_db() as con:
        con.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )
    return redirect(url_for("home"))


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

