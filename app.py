import os
import sqlite3
from functools import wraps
from flask import Flask, request, jsonify, session, redirect, url_for, render_template, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")
DB_PATH = os.environ.get("DATABASE_PATH", "studenthub.db")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            roll_no TEXT NOT NULL,
            course TEXT NOT NULL,
            email TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            if request.path.startswith("/api/"):
                return jsonify({"error": "Login required"}), 401
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def home():
    return redirect(url_for("dashboard") if session.get("user_id") else url_for("login"))

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter all details. Password must be at least 6 characters.", "error")
            return render_template("signup.html")
        try:
            with db() as con:
                con.execute("INSERT INTO users(name,email,password) VALUES(?,?,?)",
                            (name, email, generate_password_hash(password)))
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.", "error")
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with db() as con:
            user = con.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            return redirect(url_for("dashboard"))
        flash("Incorrect email or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    with db() as con:
        students = con.execute("SELECT * FROM students WHERE user_id=? ORDER BY id DESC",
                               (session["user_id"],)).fetchall()
    return render_template("dashboard.html", students=students, name=session.get("name"))

# REST API: all records are scoped to the logged-in user.
@app.route("/api/students", methods=["GET", "POST"])
@login_required
def students_api():
    if request.method == "GET":
        with db() as con:
            rows = con.execute("SELECT id,name,roll_no,course,email FROM students WHERE user_id=? ORDER BY id DESC",
                               (session["user_id"],)).fetchall()
        return jsonify([dict(r) for r in rows])
    data = request.get_json(silent=True) or request.form
    required = ["name", "roll_no", "course", "email"]
    if any(not str(data.get(k, "")).strip() for k in required):
        return jsonify({"error": "name, roll_no, course and email are required"}), 400
    with db() as con:
        cur = con.execute("INSERT INTO students(user_id,name,roll_no,course,email) VALUES(?,?,?,?,?)",
                          (session["user_id"], *(str(data[k]).strip() for k in required)))
        student_id = cur.lastrowid
    return jsonify({"message": "Student added", "id": student_id}), 201

@app.route("/api/students/<int:student_id>", methods=["GET", "PUT", "DELETE"])
@login_required
def student_detail_api(student_id):
    with db() as con:
        row = con.execute("SELECT id,name,roll_no,course,email FROM students WHERE id=? AND user_id=?",
                          (student_id, session["user_id"])).fetchone()
        if not row:
            return jsonify({"error": "Student not found"}), 404
        if request.method == "GET":
            return jsonify(dict(row))
        if request.method == "DELETE":
            con.execute("DELETE FROM students WHERE id=? AND user_id=?", (student_id, session["user_id"]))
            return jsonify({"message": "Student deleted"})
        data = request.get_json(silent=True) or {}
        fields = {k: str(data.get(k, row[k])).strip() for k in ["name","roll_no","course","email"]}
        if any(not v for v in fields.values()):
            return jsonify({"error": "All fields are required"}), 400
        con.execute("UPDATE students SET name=?,roll_no=?,course=?,email=? WHERE id=? AND user_id=?",
                    (fields["name"],fields["roll_no"],fields["course"],fields["email"],student_id,session["user_id"]))
        return jsonify({"message": "Student updated"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
else:
    init_db()
