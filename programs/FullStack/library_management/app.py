from flask import (
    Flask, send_from_directory, request, jsonify, session
)
from werkzeug.security import generate_password_hash, check_password_hash
from pathlib import Path
import sqlite3

app = Flask(__name__)

app.secret_key = "replace-this-with-a-random-secret"

# Project folder location
BASE_DIR = Path(__file__).resolve().parent


def create_database():
    conn = sqlite3.connect(BASE_DIR / "library.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Serve the HTML pages
@app.route("/")
def home():
    return send_from_directory(BASE_DIR / "pages", "login.html")

@app.route("/register")
def register_page():
    return send_from_directory(BASE_DIR / "pages", "register.html")


@app.route("/dashboard")
def dashboard_page():
    if "user_id" not in session:
        return send_from_directory(BASE_DIR / "pages", "login.html"), 401

    return send_from_directory(BASE_DIR / "pages", "dashboard.html")



@app.route("/books")
def books_page():
    if "user_id" not in session:
        return send_from_directory(BASE_DIR / "pages", "login.html"), 401

    return send_from_directory(BASE_DIR / "pages", "books.html")


@app.route("/api/register", methods=["POST"])
def register_user():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    if len(password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters"
        }), 400

    hashed_password = generate_password_hash(password)

    try:
        conn = sqlite3.connect(BASE_DIR / "library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Registration successful!"}), 201

    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"message": "Email is already registered"}), 409


@app.route("/api/login", methods=["POST"])
def login_user():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    conn = sqlite3.connect(BASE_DIR / "library.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, email, password FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user is None or not check_password_hash(user[3], password):
        return jsonify({"message": "Invalid email or password"}), 401

    session.clear()
    session["user_id"] = user[0]
    session["user_name"] = user[1]

    return jsonify({
        "message": "Login successful!",
        "redirect": "/dashboard"
    }), 200



@app.route("/api/logout", methods=["POST"])
def logout_user():
    session.clear()

    return jsonify({
        "message": "Logged out successfully",
        "redirect": "/"
    }), 200


@app.route("/api/books", methods=["POST"])
def add_book():
    # Check whether the user is logged in
    if "user_id" not in session:
        return jsonify({"message": "Please log in first"}), 401

    # Get book details sent by JavaScript
    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    title = data.get("title", "").strip()
    author = data.get("author", "").strip()

    if not title or not author:
        return jsonify({
            "message": "Title and author are required"
        }), 400

    # Save the book in SQLite
    conn = sqlite3.connect(BASE_DIR / "library.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (title, author)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Book added successfully!"}), 201


@app.route("/api/books", methods=["GET"])
def get_books():
    # Check whether the user is logged in
    if "user_id" not in session:
        return jsonify({"message": "Please log in first"}), 401

    conn = sqlite3.connect(BASE_DIR / "library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, author FROM books")
    books = cursor.fetchall()

    conn.close()

    # Convert database records into JSON
    book_list = []

    for book in books:
        book_list.append({
            "id": book[0],
            "title": book[1],
            "author": book[2]
        })

    return jsonify(book_list), 200


@app.route("/api/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    # Check whether the user is logged in
    if "user_id" not in session:
        return jsonify({"message": "Please log in first"}), 401

    conn = sqlite3.connect(BASE_DIR / "library.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )

    conn.commit()

    deleted_count = cursor.rowcount

    conn.close()

    if deleted_count == 0:
        return jsonify({"message": "Book not found"}), 404

    return jsonify({"message": "Book deleted successfully!"}), 200


@app.route("/api/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    # Check whether the user is logged in
    if "user_id" not in session:
        return jsonify({"message": "Please log in first"}), 401

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    title = data.get("title", "").strip()
    author = data.get("author", "").strip()

    if not title or not author:
        return jsonify({
            "message": "Title and author are required"
        }), 400

    conn = sqlite3.connect(BASE_DIR / "library.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE books SET title = ?, author = ? WHERE id = ?",
        (title, author, book_id)
    )

    conn.commit()
    updated_count = cursor.rowcount
    conn.close()

    if updated_count == 0:
        return jsonify({"message": "Book not found"}), 404

    return jsonify({"message": "Book updated successfully!"}), 200

@app.route("/api/profile", methods=["GET"])
def get_profile():
    if "user_id" not in session:
        return jsonify({"message": "Please log in first"}), 401

    return jsonify({
        "name": session["user_name"]
    }), 200

if __name__ == "__main__":
    create_database()
    app.run(debug=True)