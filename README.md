Student Management System

A simple web application to manage student records, built with **Python (Flask)** and **MySQL**. It supports full CRUD operations, search and filtering, and a reports page powered by SQL queries.

## Screenshot

![Student Management System Dashboard](screenshots/dashboard.png)

## Features

- **Add** new students (name, age, email, course, marks)
- **View** all students in a table
- **Update** existing student details
- **Delete** students (with a confirmation prompt)
- **Search** students by name
- **Filter** students by course
- **Reports page** showing:
  - Total students, average, highest and lowest marks
  - Top 3 students by marks
  - Number of students and average marks per course
- The database and table are **created automatically** on first run

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Flask |
| Database | MySQL |
| DB connector | mysql-connector-python |
| Frontend | HTML, CSS (Jinja2 templates) |

## Project Structure

```
Student-Management-System/
├── app.py                  # Flask app: routes and database code
├── requirements.txt        # Python packages needed
├── README.md
├── screenshots/
│   └── dashboard.png
└── templates/
    ├── base.html           # Common layout (navbar, styling)
    ├── index.html          # Student list, search and filter
    ├── form.html           # Add / Edit student form
    └── reports.html        # Reports page
```

## Database Design

Database: `student_db` | Table: `students`

| Column | Type | Notes |
|--------|------|-------|
| id | INT | Primary key, auto increment |
| name | VARCHAR(100) | Required |
| age | INT | |
| email | VARCHAR(100) | Unique |
| course | VARCHAR(50) | |
| marks | DECIMAL(5,2) | |



## SQL Concepts Used

| Concept | Where it is used |
|---------|------------------|
| `INSERT` | Adding a student |
| `SELECT` | Viewing students |
| `UPDATE` | Editing a student |
| `DELETE` | Removing a student |
| `WHERE` / `LIKE` | Search by name, filter by course |
| `ORDER BY` / `LIMIT` | Top 3 students |
| `COUNT`, `AVG`, `MAX`, `MIN` | Statistics on the reports page |
| `GROUP BY` | Students and average marks per course |
| `PRIMARY KEY`, `UNIQUE` | Student ID and email constraints |

## Key Points

- Uses **parameterized queries** (`%s` placeholders) to prevent SQL injection.
- Handles errors such as duplicate emails and invalid input, and shows friendly messages.
- Changes are saved with `commit()`; connections are closed after each operation.

## Future Improvements

- User login for admin access
- Pagination for large student lists
- Export student data to CSV
- Deploy online (for example on Render)

## Author

**Sujal Sharma** · [GitHub](https://github.com/Sujalsharma745)
