import pymysql
# add, view, delete are available
# include update and search
# ==========================
# DATABASE CONNECTION (TO A SQL DB)
# ==========================

connection = pymysql.connect(
    host="", # HOSTNAME
    user="", # USERNAME
    password="", # PASSWORD
    database="", # DATABASE
    port=3306, # PORT NUMBER
    autocommit=True
)

cursor = connection.cursor()

print("Connected successfully!")

# CREATE TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    `Student ID` VARCHAR(20) PRIMARY KEY,
    `Student Name` VARCHAR(100) NOT NULL,
    `CGPA` DECIMAL(3,2) NOT NULL
)
""")

# add student
def add_student():

    student_id = input("Enter Student ID: ")
    student_name = input("Enter Student Name: ")
    cgpa = float(input("Enter CGPA: "))

    cursor.execute("""
    INSERT INTO students (`Student ID`, `Student Name`, `CGPA`)
    VALUES (%s, %s, %s)
    """, (student_id, student_name, cgpa))

    connection.commit()

    print("Student record added successfully.")


# view all students
def view_students():

    cursor.execute("""
    SELECT * FROM students
    """)

    records = cursor.fetchall()

    print("\nStudent Records")
    print("-" * 55)

    print(f"{'Student ID':<15}{'Student Name':<25}{'CGPA'}")

    print("-" * 55)

    for row in records:

        print(f"{row[0]:<15}{row[1]:<25}{row[2]}")


# delete student
def delete_student():

    student_id = input("Enter Student ID to delete: ")

    cursor.execute("""
    DELETE FROM students
    WHERE `Student ID`=%s
    """, (student_id,))

    connection.commit()

    if cursor.rowcount > 0:

        print("Student record deleted successfully.")

    else:

        print("Student not found.")


## Incldue prompt for CRUD operations | TODO: remvove dummy data while testing CRUD operations 

while True:

    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Program terminated.")
        break

    else:
        print("Invalid choice. Try again.")
