
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("\n========== DATABASE CHECK ==========")

# Check tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

print("\nTables:")
print(cursor.fetchall())

# Check students table columns
cursor.execute("PRAGMA table_info(students)")

print("\nStudents Table Columns:")

columns = cursor.fetchall()

for column in columns:
    print(column)

# Check student records
cursor.execute("SELECT * FROM students")

print("\nStudent Records:")

records = cursor.fetchall()

for record in records:
    print(record)

print("\nTotal Students:", len(records))

conn.close()

print("\n========== CHECK COMPLETED ==========")
