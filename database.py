import sqlite3
from datetime import datetime

DB_PATH = "database/college.db"

def create_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        course TEXT,
        qualification TEXT,
        percentage REAL,
        admission_date TEXT
    )
    """)

    conn.commit()
    conn.close()


create_database()


def save_student(name, email, phone,
                 course, qualification, percentage):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    admission_date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        INSERT INTO students
        (
            name,
            email,
            phone,
            course,
            qualification,
            percentage,
            admission_date
        )
        VALUES(?,?,?,?,?,?,?)
    """,
    (
        name,
        email,
        phone,
        course,
        qualification,
        percentage,
        admission_date
    ))

    conn.commit()
    conn.close()


def execute_query(query, params=()):

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(query, params)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_total_students():

    rows = execute_query(
        "SELECT COUNT(*) AS total FROM students"
    )

    return rows[0]["total"]



def get_all_students():

    rows = execute_query(
        "SELECT * FROM students"
    )

    return [dict(row) for row in rows]


def get_students_by_course():

    rows = execute_query("""
        SELECT
            course,
            COUNT(*) AS total
        FROM students
        GROUP BY course
        ORDER BY total DESC
    """)

    return [dict(row) for row in rows]


def get_average_percentage():

    rows = execute_query("""
        SELECT
            ROUND(AVG(percentage),2)
            AS average_percentage
        FROM students
    """)

    return rows[0]["average_percentage"]

def get_students_above_percentage(value):

    rows = execute_query("""
        SELECT *
        FROM students
        WHERE percentage >= ?
    """, (value,))

    return [dict(row) for row in rows]

def get_admissions_today():

    today = datetime.now().strftime("%Y-%m-%d")

    rows = execute_query("""
        SELECT COUNT(*) AS total
        FROM students
        WHERE admission_date = ?
    """, (today,))

    return rows[0]["total"]

def get_admissions_this_week():

    rows = execute_query("""
        SELECT COUNT(*) AS total
        FROM students
        WHERE admission_date >=
        date('now','-7 day')
    """)

    return rows[0]["total"]

def get_weekly_course_admissions():

    rows = execute_query("""
        SELECT
            course,
            COUNT(*) AS total
        FROM students
        WHERE admission_date >=
        date('now','-7 day')
        GROUP BY course
        ORDER BY total DESC
    """)

    return [dict(row) for row in rows]