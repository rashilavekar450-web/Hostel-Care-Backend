
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

import sqlite3
import os
from datetime import datetime
from queries.analytics import complaints_per_category, complaints_per_hostel, pending_complaints, complaint_statistics

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'database', 'hostelcare.db')


def connect_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    except Exception as e:
        print(f"[ERROR] Database connection error: {e}")
        return None


def register_student(student_id, name, hostel_name, room_number):
    conn = connect_db()
    if not conn:
        return

    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT OR IGNORE INTO Hostels (hostel_name) VALUES (?)",
            (hostel_name,)
        )

        cursor.execute(
            "SELECT hostel_id FROM Hostels WHERE hostel_name = ?",
            (hostel_name,)
        )

        hostel_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO Students (student_id, name, hostel_id, room_number)
            VALUES (?, ?, ?, ?)
        """, (student_id, name, hostel_id, room_number))

        conn.commit()
        print(f"\n[SUCCESS] Student '{name}' registered!\n")

    except sqlite3.IntegrityError:
        print("\n[ERROR] Student ID already exists!\n")

    except Exception as e:
        print(f"\n[ERROR] {e}\n")

    finally:
        conn.close()


def submit_complaint(student_id, description):

    conn = connect_db()
    if not conn:
        return

    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT name FROM Students WHERE student_id = ?",
            (student_id,)
        )

        if not cursor.fetchone():
            print(f"\n[ERROR] Student '{student_id}' not found!\n")
            return

        cursor.execute("SELECT category_name FROM Categories")
        categories = [c[0] for c in cursor.fetchall()]

        print("\nAvailable Categories:")
        for c in categories:
            print("-", c)

        category_name = input("Category: ").strip()

        cursor.execute(
            "SELECT category_id FROM Categories WHERE category_name = ?",
            (category_name,)
        )

        cat = cursor.fetchone()

        if not cat:
            print("\n[ERROR] Invalid category!\n")
            return

        category_id = cat[0]

        cursor.execute(
            "SELECT status_id FROM Status WHERE status_name = 'Submitted'"
        )

        status_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO Complaints
            (student_id, category_id, status_id, description, date_submitted)
            VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            category_id,
            status_id,
            description,
            datetime.now().strftime("%Y-%m-%d")
        ))

        conn.commit()

        print("\n[SUCCESS] Complaint submitted!\n")

    except Exception as e:
        print(f"\n[ERROR] {e}\n")

    finally:
        conn.close()


def view_complaints(student_id=None):

    conn = connect_db()
    if not conn:
        return

    cursor = conn.cursor()

    try:
        query = """
        SELECT c.complaint_id, c.student_id, cat.category_name,
               c.description, s.status_name, c.date_submitted
        FROM Complaints c
        JOIN Categories cat ON c.category_id = cat.category_id
        JOIN Status s ON c.status_id = s.status_id
        """

        if student_id:
            cursor.execute(query + " WHERE c.student_id = ?", (student_id,))
        else:
            cursor.execute(query)

        complaints = cursor.fetchall()

        if not complaints:
            print("\nNo complaints found.\n")
            return

        print("\n" + "-" * 70)

        for c in complaints:
            print(f"Complaint ID : {c[0]}")
            print(f"Student ID   : {c[1]}")
            print(f"Category     : {c[2]}")
            print(f"Description  : {c[3]}")
            print(f"Status       : {c[4]}")
            print(f"Date         : {c[5]}")
            print("-" * 70)

    except Exception as e:
        print(f"\n[ERROR] {e}\n")

    finally:
        conn.close()


def update_complaint_status():

    conn = connect_db()
    if not conn:
        return

    cursor = conn.cursor()

    complaint_id = input("Enter Complaint ID: ").strip()

    print("Statuses: Submitted / In Progress / Resolved")

    new_status_name = input("Enter new status: ").strip()

    try:
        cursor.execute(
            "SELECT status_id FROM Status WHERE status_name = ?",
            (new_status_name,)
        )

        status = cursor.fetchone()

        if not status:
            print("\n[ERROR] Invalid status name.\n")
            return

        cursor.execute("""
            UPDATE Complaints
            SET status_id = ?
            WHERE complaint_id = ?
        """, (status[0], complaint_id))

        conn.commit()

        if cursor.rowcount == 0:
            print("\n[ERROR] Complaint not found.\n")
        else:
            print("\n[SUCCESS] Complaint status updated!\n")

    except Exception as e:
        print(f"[ERROR] {e}")

    finally:
        conn.close()


def analytics_menu():

    while True:

        print("\nAnalytics Menu")
        print("1 Complaints per Category")
        print("2 Complaints per Hostel")
        print("3 Pending Complaints")
        print("4 Complaint Statistics")
        print("5 Back")

        choice = input("Choose option: ")

        if choice == "1":
            complaints_per_category()

        elif choice == "2":
            complaints_per_hostel()

        elif choice == "3":
            pending_complaints()
        elif choice == "4":
            complaint_statistics()

        elif choice == "5":
            break

        else:
            print("Invalid option")


def main_menu():

    while True:

        print("\n" + "=" * 60)
        print("HOSTELCARE COMPLAINT MANAGEMENT SYSTEM")
        print("=" * 60)

        print("1 Register Student")
        print("2 Submit Complaint")
        print("3 View Your Complaints")
        print("4 View All Complaints (Admin)")
        print("5 Update Complaint Status (Admin)")
        print("6 Analytics")
        print("7 Exit")

        print("=" * 60)

        choice = input("Enter choice: ").strip()

        if choice == "1":

            student_id = input("Student ID: ")
            name = input("Name: ")
            hostel = input("Hostel: ")
            room = input("Room: ")

            register_student(student_id, name, hostel, room)

        elif choice == "2":

            student_id = input("Student ID: ")
            description = input("Description: ")

            submit_complaint(student_id, description)

        elif choice == "3":

            student_id = input("Student ID: ")
            view_complaints(student_id)

        elif choice == "4":

            view_complaints()

        elif choice == "5":

            update_complaint_status()

        elif choice == "6":

            analytics_menu()

        elif choice == "7":

            print("\nGoodbye!\n")
            break

        else:

            print("\nInvalid choice\n")


if __name__ == "__main__":
    main_menu()