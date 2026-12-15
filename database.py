
import sqlite3

DATABASE_NAME = "students.db"


# Database connection
def get_connection():
    return sqlite3.connect(DATABASE_NAME)


# Create table and update existing database
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            class_name TEXT NOT NULL DEFAULT '',
            year TEXT NOT NULL DEFAULT '',
            phone_number TEXT NOT NULL DEFAULT ''
        )
    """)

    cursor.execute("PRAGMA table_info(students)")
    columns = [column[1] for column in cursor.fetchall()]

    if "class_name" not in columns:
        cursor.execute("""
            ALTER TABLE students
            ADD COLUMN class_name TEXT NOT NULL DEFAULT ''
        """)

    if "year" not in columns:
        cursor.execute("""
            ALTER TABLE students
            ADD COLUMN year TEXT NOT NULL DEFAULT ''
        """)

    if "phone_number" not in columns:
        cursor.execute("""
            ALTER TABLE students
            ADD COLUMN phone_number TEXT NOT NULL DEFAULT ''
        """)

    conn.commit()
    conn.close()


# Add student
def add_student_db(first_name, last_name, age, gender,
                   student_class, year, phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (first_name, last_name, age, gender,
         class_name, year, phone_number)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        first_name,
        last_name,
        age,
        gender,
        student_class,
        year,
        phone
    ))

    conn.commit()
    conn.close()


# Show all students
def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, first_name, last_name, age, gender,
               class_name, year, phone_number
        FROM students
        ORDER BY id DESC
    """)

    students = cursor.fetchall()
    conn.close()

    return students


# Search student
def get_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, first_name, last_name, age, gender,
               class_name, year, phone_number
        FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()
    conn.close()

    return student


# Update student
def update_student_db(student_id, first_name, last_name,
                      age, gender, student_class, year, phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET first_name = ?,
            last_name = ?,
            age = ?,
            gender = ?,
            class_name = ?,
            year = ?,
            phone_number = ?
        WHERE id = ?
    """, (
        first_name,
        last_name,
        age,
        gender,
        student_class,
        year,
        phone,
        student_id
    ))

    conn.commit()
    conn.close()


# Delete student
def delete_student_db(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()
