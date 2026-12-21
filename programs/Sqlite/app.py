
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def home():
    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("students.html", students=students)


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name")
        course = request.form.get("course")
        email = request.form.get("email")

        conn = sqlite3.connect("college.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students (name, course, email) VALUES (?, ?, ?)",
            (name, course, email)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_student.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form.get("name")
        course = request.form.get("course")
        email = request.form.get("email")

        cursor.execute(
            "UPDATE students SET name=?, course=?, email=? WHERE id=?",
            (name, course, email, id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cursor.fetchone()
    conn.close()

    if student is None:
        return "Student not found", 404

    return render_template("edit_student.html", student=student)


@app.route("/delete/<int:id>")
def delete_student(id):
    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")




if __name__ == "__main__":
    app.run(debug=True)
