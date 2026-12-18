
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("student.db")

# Create cursor
cursor = connection.cursor()

# Create STUDENT table
table_info = """
CREATE TABLE IF NOT EXISTS STUDENT(
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
)
"""

cursor.execute(table_info)

# Insert 10 student records
students = [
    ("Krish", "Data Science", "A", 90),
    ("John", "Data Science", "B", 100),
    ("Mukesh", "Data Science", "A", 86),
    ("Jacob", "DEVOPS", "A", 50),
    ("Dipesh", "DEVOPS", "A", 35),
    ("Vinay", "Computer Science", "A", 95),
    ("Rahul", "Computer Science", "B", 88),
    ("Amit", "Data Science", "C", 78),
    ("Priya", "DEVOPS", "B", 92),
    ("Neha", "Computer Science", "A", 85)
]

cursor.executemany(
    "INSERT INTO STUDENT VALUES (?, ?, ?, ?)",
    students
)

# Display all records
print("The inserted student records are:")

data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

# Commit changes
connection.commit()

# Close connection
connection.close()

print("Records inserted successfully!")
