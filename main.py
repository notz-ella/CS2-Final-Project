# Kristina "Ella" Isabella C. Sur
# G8 - Sampaguita

import sqlite3
import re

DB_NAME = "students.db"
itemCount = 0

def connect_db():
    return sqlite3.connect(DB_NAME)

def setup_db():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            birthdate TEXT NOT NULL,
            place_of_birth TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            contact_number TEXT NOT NULL,
            section TEXT NOT NULL,
            league_color TEXT NOT NULL
        )
    """)
    
    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        initial_students = [
            ('2024-001', 'Kristina', 'C.', 'Sur', 'Female', '01/01/2012', 'CDO', 'ella@email.com', '09123456789', 'Sampaguita', 'Blue'),
            ('2024-002', 'Alexander', 'J.', 'Smith', 'Male', '05/12/2011', 'Manila', 'alex@email.com', '09171234567', 'Sampaguita', 'Red'),
            ('2024-003', 'Elena', 'M.', 'Petrova', 'Female', '08/22/2011', 'Davao', 'elena@email.com', '09187654321', 'Sampaguita', 'Yellow'),
            ('2024-004', 'Hiroshi', 'K.', 'Tanaka', 'Male', '11/30/2011', 'Cebu', 'hiro@email.com', '09159876543', 'Dahlia', 'Green'),
            ('2024-005', 'Amara', 'L.', 'Okonkwo', 'Female', '02/14/2012', 'Iligan', 'amara@email.com', '09223334444', 'Kamia', 'Blue'),
            ('2024-006', 'Sebastian', 'V.', 'Gomez', 'Male', '06/19/2011', 'Balo-i', 'seb@email.com', '09334445555', 'Rosal', 'Red'),
            ('2024-007', 'Chloe', 'R.', 'Lefebvre', 'Female', '03/19/2012', 'CDO', 'chloe@email.com', '09445556666', 'Dahlia', 'Yellow'),
            ('2024-008', 'Liam', 'S.', 'O Connor', 'Male', '11/30/2011', 'Manila', 'liam@email.com', '09556667777', 'Kamia', 'Green'),
            ('2024-009', 'Anya', 'T.', 'Singh', 'Female', '01/06/2012', 'Davao', 'anya@email.com', '09667778888', 'Rosal', 'Blue'),
            ('2024-010', 'Lucas', 'P.', 'Mueller', 'Male', '03/22/2011', 'Cebu', 'lucas@email.com', '09778889999', 'Sampaguita', 'Red')
        ]
        cursor.executemany("INSERT INTO students VALUES (?,?,?,?,?,?,?,?,?,?,?)", initial_students)
        conn.commit()
    conn.close()

def update_item_count():
    global itemCount
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM students")
    itemCount = cursor.fetchone()[0]
    conn.close()

def validate(prompt, pattern, error_msg):
    while True:
        value = input(prompt).strip()
        if re.fullmatch(pattern, value):
            return value
        print(f"Invalid Input: {error_msg}")

def add_student():
    print("\n--- Add Student ---")
    sid = validate("Student ID (YYYY-XXX): ", r"20\d{2}-\d{3}", "Format must be YYYY-XXX")
    fname = validate("First Name: ", r"[A-Za-z\s\.]+", "Alphanumerical characters only")
    mname = validate("Middle Name: ", r"[A-Za-z\s\.]+", "Alphanumerical characters only")
    lname = validate("Last Name: ", r"[A-Za-z\s\.]+", "Alphanumerical characters only")
    gender = validate("Gender (Male, Female, Others): ", r"(Male|Female|Others)", "Choose Male, Female, or Others")
    bday = validate("Birthdate (MM/DD/YYYY): ", r"\d{2}/\d{2}/\d{4}", "Format must be MM/DD/YYYY")
    pob = input("Birthplace: ").strip()
    email = validate("Email: ", r"[^@]+@[^@]+\.[^@]+", "Standard email format required")
    contact = validate("Contact Number: ", r"(\+639|09)\d{9}", "+639 or 09 phone number format")
    section = validate("Section (Dahlia, Rosal, Kamia, Sampaguita): ", r"(Dahlia|Rosal|Kamia|Sampaguita)", "Invalid section")
    league = validate("League Color (Red, Yellow, Green, Blue): ", r"(Red|Yellow|Green|Blue)", "Invalid color")

    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students VALUES (?,?,?,?,?,?,?,?,?,?,?)", 
                       (sid, fname, mname, lname, gender, bday, pob, email, contact, section, league))
        conn.commit()
        print("Student added successfully.")
    except sqlite3.IntegrityError:
        print("Error: Student ID or Email already exists.")
    finally:
        conn.close()
        update_item_count()

def view_students():
    print("\n--- Student List ---")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No records found.")
    else:
        for row in rows:
            print(row)

def update_student():
    sid = input("\nEnter Student ID to update (YYYY-XXX): ")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    student = cursor.fetchone()
    
    if not student:
        print("Student not found.")
        conn.close()
        return

    print(f"\nUpdating record for: {student[1]} {student[3]}")
    print("1. Last Name\n2. Gender\n3. Email\n4. Contact Number\n5. Section\n6. League Color\n7. Cancel")
    
    sub_choice = input("\nEnter choice (1-7): ")

    if sub_choice == '1':
        new_val = validate("New Last Name: ", r"[A-Za-z\s\.]+", "Letters only")
        cursor.execute("UPDATE students SET last_name = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '2':
        new_val = validate("New Gender: ", r"(Male|Female|Others)", "Male, Female, or Others")
        cursor.execute("UPDATE students SET gender = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '3':
        new_val = validate("New Email: ", r"[^@]+@[^@]+\.[^@]+", "Invalid email format")
        cursor.execute("UPDATE students SET email = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '4':
        new_val = validate("New Contact Number: ", r"(\+639|09)\d{9}", "Invalid phone format")
        cursor.execute("UPDATE students SET contact_number = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '5':
        new_val = validate("New Section: ", r"(Dahlia|Rosal|Kamia|Sampaguita)", "Invalid section")
        cursor.execute("UPDATE students SET section = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '6':
        new_val = validate("New League Color: ", r"(Red|Yellow|Green|Blue)", "Invalid color")
        cursor.execute("UPDATE students SET league_color = ? WHERE id = ?", (new_val, sid))
    elif sub_choice == '7':
        conn.close()
        return

    conn.commit()
    conn.close()
    print("Record updated successfully.")

def delete_student():
    sid = input("\nEnter Student ID to delete: ")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (sid,))
    if cursor.rowcount > 0:
        print("Record deleted.")
    else:
        print("Student not found.")
    conn.commit()
    conn.close()
    update_item_count()

setup_db()
update_item_count()

while True:
    print("\n---- Student Information System ----")
    print("1. Add Student\n2. View Students\n3. Update Student\n4. Delete Student\n5. Exit")
    choice = input("\nEnter choice: ")

    if choice == '1': add_student()
    elif choice == '2': view_students()
    elif choice == '3': update_student()
    elif choice == '4': delete_student()
    elif choice == '5':
        print("Exiting...")
        break
    else: print("Invalid choice.")