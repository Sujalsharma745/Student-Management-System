# Student Management System (Python + MySQL)

A simple command-line application to manage student records using Python and MySQL.

## Features
- **Create** – add a new student
- **Read** – view all students, search by ID
- **Update** – change a student's course and marks
- **Delete** – remove a student
- **Queries** – search by name (LIKE), filter by course (WHERE), top 3 students (ORDER BY + LIMIT), count/average/max/min marks (aggregates), students per course (GROUP BY)

## Tech Stack
Python 3, MySQL, `mysql-connector-python`

## How to Run
1. Install MySQL and make sure it is running.
2. Install the connector:
   ```
   pip install mysql-connector-python
   ```
3. Open `student_management.py` and set your MySQL password in `DB_CONFIG`.
4. Run:
   ```
   python student_management.py
   ```
The database `student_db` and the `students` table are created automatically on first run.

## Database Table
| Column | Type | Note |
|--------|------|------|
| id | INT | Primary key, auto increment |
| name | VARCHAR(100) | Required |
| age | INT | |
| email | VARCHAR(100) | Unique |
| course | VARCHAR(50) | |
| marks | DECIMAL(5,2) | |

## Project Structure
```
student_management/
├── student_management.py   # all the code
└── README.md
```

---

## How to Explain This to a Recruiter (30-second pitch)
"I built a Student Management System using Python and MySQL. It's a menu-driven console app that performs CRUD operations on student records. I used parameterized queries to prevent SQL injection, and I added reporting queries like top scorers, average marks, and students per course using SQL aggregate functions and GROUP BY."

## Likely Interview Questions & Answers
**1. What is CRUD?** Create, Read, Update, Delete. The four basic database operations. They map to INSERT, SELECT, UPDATE, DELETE.

**2. How does Python talk to MySQL?** Through `mysql-connector-python`. I create a connection, get a cursor, execute SQL with it, commit changes, and close both.

**3. Why `%s` placeholders instead of putting values in the string?** They are parameterized queries. They prevent SQL injection because the values are never treated as SQL code.

**4. Why `conn.commit()`?** INSERT, UPDATE and DELETE are not saved permanently until committed. SELECT doesn't need it.

**5. What are PRIMARY KEY and UNIQUE?** Primary key uniquely identifies each row (`id`). UNIQUE on email stops two students having the same email.

**6. What is GROUP BY?** It groups rows by a column so aggregate functions (COUNT, AVG) are calculated per group, e.g. per course.

**7. What error handling did you add?** `try/except` for database errors and for invalid input (like typing text instead of a number).

**8. What would you improve?** Add a login system, a GUI (Tkinter) or web UI (Flask), input validation, and move config to environment variables.
