import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# 🔷 Add Student
def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    cursor.execute(
        "INSERT INTO students (name, age, course, marks) VALUES (?, ?, ?, ?)",
        (name, age, course, marks)
    )
    conn.commit()
    print("✅ Student Added Successfully!")


# 🔷 View Students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    if not rows:
        print("⚠️ No records found")
    else:
        print("\n--- Student Records ---")
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}, Marks: {row[4]}")


# 🔷 Update Student
def update_student():
    try:
        id = int(input("Enter Student ID: "))
    except:
        print("❌ Invalid ID! Enter number only.")
        return

    name = input("Enter New Name: ")

    cursor.execute("UPDATE students SET name=? WHERE id=?", (name, id))
    conn.commit()
    print("✅ Updated Successfully!")


# 🔷 Delete Student
def delete_student():
    try:
        id = int(input("Enter Student ID: "))
    except:
        print("❌ Invalid ID! Enter number only.")
        return

    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    print("✅ Deleted Successfully!")


# 🔷 Search Student
def search_student():
    name = input("Enter name to search: ")

    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()

    if rows:
        print("\n--- Search Results ---")
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}, Marks: {row[4]}")
    else:
        print("❌ No student found")


# 🔷 Main Menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")
    print("6. Search Student")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        update_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        print("👋 Exiting...")
        break
    elif choice == '6':
        search_student()
    else:
        print("❌ Invalid choice")

# Close database
conn.close()