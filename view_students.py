
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")

# Create cursor
cursor = conn.cursor()

# Fetch all student records
cursor.execute("SELECT * FROM students")

students = cursor.fetchall()

# Display records
print("\n===== STUDENT RECORDS =====\n")

if students:
    for student in students:
        print("ID:", student[0])
        print("Name:", student[1])
        print("Email:", student[2])
        print("Phone:", student[3])
        print("Course:", student[4])
        print("Age:", student[5])
        print("--------------------------")
else:
    print("No student records found.")

# Close connection
conn.close()
