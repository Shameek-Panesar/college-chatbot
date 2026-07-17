import sqlite3
import random
from datetime import datetime, timedelta

DB_PATH = "database/college.db"

first_names = [
    "Rahul", "Priya", "Aman", "Sneha", "Rohit", "Neha", "Arjun",
    "Ananya", "Karan", "Meera", "Vivek", "Aditi", "Harsh",
    "Kavya", "Sarthak", "Divya", "Akash", "Riya", "Nikhil",
    "Tanvi", "Yash", "Mohit", "Simran", "Ishita", "Deepak"
]

last_names = [
    "Sharma", "Singh", "Patel", "Gupta", "Verma",
    "Kapoor", "Kumar", "Das", "Joshi", "Malhotra",
    "Arora", "Nair", "Yadav", "Jain", "Iyer",
    "Roy", "Soni", "Agarwal", "Kulkarni", "Reddy",
    "Menon", "Bansal", "Chawla", "Mishra"
]

courses = [
    "CSE",
    "AI & DS",
    "IT",
    "ECE",
    "BCA",
    "Mechanical",
    "Civil"
]

qualifications = [
    "12th",
    "Diploma"
]


def random_date():
    """
    Random admission date within last 180 days.
    """
    days = random.randint(0, 180)
    return (
        datetime.now() - timedelta(days=days)
    ).strftime("%Y-%m-%d")


conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

for i in range(600):

    first = random.choice(first_names)
    last = random.choice(last_names)

    name = f"{first} {last}"

    email = (
        first.lower()
        + "."
        + last.lower()
        + str(i)
        + "@gmail.com"
    )

    phone = "9" + "".join(
        random.choice("0123456789")
        for _ in range(9)
    )

    course = random.choices(
        population=courses,
        weights=[30, 20, 15, 10, 10, 8, 7],
        k=1
    )[0]

    qualification = random.choice(qualifications)

    percentage = round(
        random.uniform(55, 98),
        2
    )

    admission_date = random_date()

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
        VALUES (?,?,?,?,?,?,?)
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

print("Successfully inserted  students.")