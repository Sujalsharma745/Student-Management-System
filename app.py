"""
Student Management System - Web Version
Python (Flask) + MySQL | CRUD operations + basic queries
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "student-management-secret"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "password",   
}
DB_NAME = "student_db"



def setup_database():
    """Create the database and students table if they don't exist."""
    conn = mysql.connector.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    cur.execute(f"USE {DB_NAME}")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT,
            email VARCHAR(100) UNIQUE,
            course VARCHAR(50),
            marks DECIMAL(5,2)
        )
    """)
    conn.commit()
    cur.close()
    conn.close()


def db(sql, params=(), fetch="all"):
    """Run one SQL statement. fetch = 'all', 'one' or 'none' (for INSERT/UPDATE/DELETE)."""
    conn = mysql.connector.connect(database=DB_NAME, **DB_CONFIG)
    cur = conn.cursor(dictionary=True)
    cur.execute(sql, params)
    if fetch == "all":
        result = cur.fetchall()
    elif fetch == "one":
        result = cur.fetchone()
    else:
        conn.commit()
        result = cur.rowcount
    cur.close()
    conn.close()
    return result


def read_form():
    f = request.form
    return (f["name"].strip(), int(f["age"]), f["email"].strip(),
            f["course"].strip(), float(f["marks"]))



@app.route("/")                                      
def index():
    q = request.args.get("q", "").strip()
    course = request.args.get("course", "").strip()

    sql = "SELECT * FROM students WHERE name LIKE %s"
    params = [f"%{q}%"]
    if course:
        sql += " AND course = %s"
        params.append(course)
    sql += " ORDER BY id"

    students = db(sql, params)
    courses = db("SELECT DISTINCT course FROM students ORDER BY course")
    return render_template("index.html", students=students, courses=courses, q=q, course=course)


@app.route("/add", methods=["GET", "POST"])        
def add():
    if request.method == "POST":
        try:
            db("INSERT INTO students (name, age, email, course, marks) VALUES (%s,%s,%s,%s,%s)",
               read_form(), fetch="none")
            flash("Student added successfully!", "success")
            return redirect(url_for("index"))
        except (Error, ValueError) as e:
            flash(f"Could not add student: {e}", "error")
    return render_template("form.html", student=None, title="Add Student")


@app.route("/edit/<int:sid>", methods=["GET", "POST"])   
def edit(sid):
    if request.method == "POST":
        try:
            name, age, email, course, marks = read_form()
            db("UPDATE students SET name=%s, age=%s, email=%s, course=%s, marks=%s WHERE id=%s",
               (name, age, email, course, marks, sid), fetch="none")
            flash("Student updated!", "success")
            return redirect(url_for("index"))
        except (Error, ValueError) as e:
            flash(f"Could not update student: {e}", "error")
    student = db("SELECT * FROM students WHERE id = %s", (sid,), fetch="one")
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("index"))
    return render_template("form.html", student=student, title="Edit Student")


@app.route("/delete/<int:sid>", methods=["POST"])    # DELETE
def delete(sid):
    db("DELETE FROM students WHERE id = %s", (sid,), fetch="none")
    flash("Student deleted!", "success")
    return redirect(url_for("index"))



@app.route("/reports")
def reports():
    stats = db("SELECT COUNT(*) AS total, AVG(marks) AS average, "
               "MAX(marks) AS highest, MIN(marks) AS lowest FROM students", fetch="one")
    top = db("SELECT * FROM students ORDER BY marks DESC LIMIT 3")
    per_course = db("SELECT course, COUNT(*) AS total, AVG(marks) AS average "
                    "FROM students GROUP BY course")
    return render_template("reports.html", stats=stats, top=top, per_course=per_course)


if __name__ == "__main__":
    try:
        setup_database()
        print("Database 'student_db' is ready. Open http://127.0.0.1:5000 in your browser.")
    except Error as e:
        print("Could not connect to MySQL. Check your password in DB_CONFIG.\n", e)
        raise SystemExit
    app.run(debug=True)
