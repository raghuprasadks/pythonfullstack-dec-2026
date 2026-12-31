from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import date
import sqlite3, os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-key')
DATABASE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'library.db')


# ---------- database ----------
def query(sql, args=(), one=False):
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    try:
        with conn:  # commits automatically
            cur = conn.execute(sql, args)
            return cur.fetchone() if one else cur.fetchall()
    finally:
        conn.close()


def init_db():
    conn = sqlite3.connect(DATABASE_PATH)
    try:
        conn.execute('PRAGMA foreign_keys = ON')
        with conn:
            conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, '
                         'username TEXT UNIQUE NOT NULL, password TEXT NOT NULL)')
            conn.execute('CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, '
                         'title TEXT NOT NULL, author TEXT NOT NULL, isbn TEXT UNIQUE, '
                         'copies INTEGER NOT NULL, available INTEGER NOT NULL)')

            member_table = conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'members'"
            ).fetchone()
            if not member_table:
                conn.execute('CREATE TABLE members (phone TEXT PRIMARY KEY, name TEXT NOT NULL, '
                             'email TEXT NOT NULL, is_active INTEGER NOT NULL DEFAULT 1)')
            else:
                member_columns = {row[1].lower(): row[1] for row in conn.execute('PRAGMA table_info(members)')}
                if 'phone' not in member_columns:
                    old_phone_column = member_columns.get('usn')
                    if not old_phone_column:
                        raise sqlite3.DatabaseError('Cannot migrate members table: USN column is missing.')
                    old_email_column = member_columns.get('email')
                    email_value = '"{}"'.format(old_email_column) if old_email_column else "''"
                    old_active_column = member_columns.get('is_active')
                    active_value = '"{}"'.format(old_active_column) if old_active_column else '1'
                    conn.execute('ALTER TABLE members RENAME TO members_legacy')
                    conn.execute('CREATE TABLE members (phone TEXT PRIMARY KEY, name TEXT NOT NULL, '
                                 'email TEXT NOT NULL, is_active INTEGER NOT NULL DEFAULT 1)')
                    conn.execute(
                        'INSERT INTO members (phone, name, email, is_active) '
                        'SELECT "{}", name, {}, {} FROM members_legacy'.format(
                            old_phone_column, email_value, active_value
                        )
                    )
                    conn.execute('DROP TABLE members_legacy')
                elif 'email' not in member_columns:
                    conn.execute("ALTER TABLE members ADD COLUMN email TEXT NOT NULL DEFAULT ''")

                member_columns = {row[1].lower() for row in conn.execute('PRAGMA table_info(members)')}
                if 'is_active' not in member_columns:
                    conn.execute('ALTER TABLE members ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1')

            conn.execute('CREATE TABLE IF NOT EXISTS issues (id INTEGER PRIMARY KEY AUTOINCREMENT, '
                         'book_id INTEGER NOT NULL, member TEXT NOT NULL, issue_date TEXT NOT NULL, '
                         'return_date TEXT, '
                         'FOREIGN KEY(book_id) REFERENCES books(id) ON DELETE CASCADE)')
    finally:
        conn.close()

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in first.', 'warning')
            return redirect(url_for('login'))
        return view(*args, **kwargs)
    return wrapped


# ---------- authentication ----------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username, password = request.form['username'].strip(), request.form['password']
        try:
            query('INSERT INTO users(username, password) VALUES (?, ?)', (username, generate_password_hash(password)))
            flash('Account created. Please log in.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already taken.', 'danger')
    return render_template('auth.html', mode='signup')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = query('SELECT * FROM users WHERE username = ?', (request.form['username'].strip(),), one=True)
        if user and check_password_hash(user['password'], request.form['password']):
            session['user_id'], session['username'] = user['id'], user['username']
            flash('Welcome back!', 'success')
            return redirect(url_for('books'))
        flash('Invalid username or password.', 'danger')
    return render_template('auth.html', mode='login')


@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out.', 'info')
    return redirect(url_for('login'))


# ---------- books: CRUD ----------
@app.route('/', methods=['GET', 'POST'])
@login_required
def books():
    if request.method == 'POST':  # Create
        title, author, isbn = (request.form[k].strip() for k in ('title', 'author', 'isbn'))
        copies = int(request.form['copies'])
        try:
            query('INSERT INTO books(title, author, isbn, copies, available) VALUES (?, ?, ?, ?, ?)',
                  (title, author, isbn or None, copies, copies))
            flash('Book added.', 'success')
        except sqlite3.IntegrityError:
            flash('A book with this ISBN already exists.', 'danger')
        return redirect(url_for('books'))
    return render_template('books.html', books=query('SELECT * FROM books ORDER BY title'))  # Read


@app.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
def edit_book(book_id):
    book = query('SELECT * FROM books WHERE id = ?', (book_id,), one=True)
    if request.method == 'POST':  # Update
        title, author, isbn = (request.form[k].strip() for k in ('title', 'author', 'isbn'))
        copies = int(request.form['copies'])
        available = book['available'] + (copies - book['copies'])  # keep issued count correct
        if available < 0:
            flash('Copies cannot be less than the number currently issued.', 'danger')
            return redirect(url_for('edit_book', book_id=book_id))
        try:
            query('UPDATE books SET title=?, author=?, isbn=?, copies=?, available=? WHERE id=?',
                  (title, author, isbn or None, copies, available, book_id))
            flash('Book updated.', 'success')
            return redirect(url_for('books'))
        except sqlite3.IntegrityError:
            flash('A book with this ISBN already exists.', 'danger')
    return render_template('edit_book.html', book=book)


@app.route('/books/delete/<int:book_id>', methods=['POST'])
@login_required
def delete_book(book_id):  # Delete
    query('DELETE FROM books WHERE id = ?', (book_id,))
    flash('Book deleted.', 'info')
    return redirect(url_for('books'))


# ---------- issue / return ----------
@app.route('/issues', methods=['GET', 'POST'])
@login_required
def issues():
    if request.method == 'POST':
        book_id = request.form.get('book_id', type=int)
        member_phone = request.form.get('member_phone', '').strip()
        if book_id is None or not member_phone:
            flash('Select a book and an existing member.', 'danger')
            return redirect(url_for('issues'))

        db = sqlite3.connect(DATABASE_PATH)
        db.row_factory = sqlite3.Row
        try:
            with db:
                member = db.execute(
                    'SELECT name, is_active FROM members WHERE phone = ?', (member_phone,)
                ).fetchone()
                if not member:
                    result = 'member'
                elif not member['is_active']:
                    result = 'inactive'
                else:
                    updated = db.execute(
                        'UPDATE books SET available = available - 1 WHERE id = ? AND available > 0',
                        (book_id,)
                    ).rowcount
                    if not updated:
                        result = 'book'
                    else:
                        book = db.execute('SELECT title FROM books WHERE id = ?', (book_id,)).fetchone()
                        db.execute('INSERT INTO issues(book_id, member, issue_date) VALUES (?, ?, ?)',
                                   (book_id, member_phone, date.today().isoformat()))
                        result = (book['title'], member['name'])
        finally:
            db.close()

        if result == 'member':
            flash('Add this member before issuing a book.', 'danger')
        elif result == 'inactive':
            flash('This member is inactive and cannot borrow books.', 'danger')
        elif result == 'book':
            flash('That book is unavailable. Choose a book with copies in stock.', 'danger')
        else:
            title, member_name = result
            flash(f'"{title}" issued to {member_name} ({member_phone}).', 'success')
        return redirect(url_for('issues'))

    return render_template(
        'issues.html',
        books=query('SELECT * FROM books WHERE available > 0 ORDER BY title'),
        members=query('SELECT phone, name FROM members WHERE is_active = 1 ORDER BY name COLLATE NOCASE'),
        issues=query('SELECT issues.*, books.title, '
                     'COALESCE(members.name, issues.member) AS member_name, '
                     'issues.member AS member_phone '
                     'FROM issues JOIN books ON issues.book_id = books.id '
                     'LEFT JOIN members ON members.phone = issues.member '
                     'ORDER BY return_date IS NOT NULL, issue_date DESC')
    )


@app.route('/issues/return/<int:issue_id>', methods=['POST'])
@login_required
def return_book(issue_id):
    issue = query('SELECT * FROM issues WHERE id = ? AND return_date IS NULL', (issue_id,), one=True)
    if issue:
        query('UPDATE issues SET return_date = ? WHERE id = ?', (date.today().isoformat(), issue_id))
        query('UPDATE books SET available = available + 1 WHERE id = ?', (issue['book_id'],))
        flash('Book returned.', 'success')
    return redirect(url_for('issues'))

@app.route('/members', methods=['GET', 'POST'])
@login_required
def members():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        if not name or not phone or not email:
            flash('Name, phone number, and email are required.', 'danger')
            return redirect(url_for('members'))
        try:
            query('INSERT INTO members (phone, name, email) VALUES (?, ?, ?)',
                  (phone, name, email))
        except sqlite3.IntegrityError:
            flash('A member with this phone number already exists.', 'danger')
        else:
            flash('Member added.', 'success')
        return redirect(url_for('members'))

    search = request.args.get('search', '').strip()
    search_pattern = f'%{search}%'
    members = query(
        'SELECT phone, name, email, is_active FROM members '
        "WHERE (? = '' OR name LIKE ? OR phone LIKE ?) "
        'ORDER BY name COLLATE NOCASE',
        (search, search_pattern, search_pattern)
    )
    return render_template('members.html', members=members, search=search)


@app.post('/members/status')
@login_required
def update_member_status():
    phone = request.form.get('phone', '').strip()
    active_value = request.form.get('is_active', '')
    if not phone or active_value not in ('0', '1'):
        flash('Invalid membership status request.', 'danger')
        return redirect(url_for('members'))

    member = query('SELECT is_active FROM members WHERE phone = ?', (phone,), one=True)
    if not member:
        flash('Member not found.', 'danger')
    elif member['is_active'] == int(active_value):
        flash('Membership status is already up to date.', 'info')
    else:
        query('UPDATE members SET is_active = ? WHERE phone = ?', (int(active_value), phone))
        flash('Membership activated.' if active_value == '1' else 'Membership deactivated.', 'success')
    return redirect(url_for('members'))


@app.post('/clear-records')
@login_required
def clear_records():
    db = sqlite3.connect(DATABASE_PATH)
    try:
        db.execute('PRAGMA foreign_keys = ON')
        with db:
            db.execute('DELETE FROM issues')
            db.execute('DELETE FROM books')
            db.execute('DELETE FROM members')
            db.execute('DELETE FROM users')
            db.execute('DELETE FROM sqlite_sequence')
    finally:
        db.close()
    session.clear()
    flash('All records and login accounts cleared. Create a new account to continue.', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
