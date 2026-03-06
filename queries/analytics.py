import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'database', 'hostelcare.db')


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    return conn


# 1 Complaints per category
def complaints_per_category():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category_name, COUNT(*) as total
        FROM Complaints
        JOIN Categories ON Complaints.category_id = Categories.category_id
        GROUP BY category_name
    """)

    print("\nComplaints per Category\n")

    for row in cursor.fetchall():
        print(f"{row[0]} : {row[1]} complaints")

    conn.close()


# 2️ Complaints per hostel
def complaints_per_hostel():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT hostel_name, COUNT(*) as total
        FROM Complaints
        JOIN Students ON Complaints.student_id = Students.student_id
        JOIN Hostels ON Students.hostel_id = Hostels.hostel_id
        GROUP BY hostel_name
    """)

    print("\nComplaints per Hostel\n")

    for row in cursor.fetchall():
        print(f"{row[0]} : {row[1]} complaints")

    conn.close()


# 3️ Pending complaints
def pending_complaints():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT complaint_id, student_id, description
        FROM Complaints
        JOIN Status ON Complaints.status_id = Status.status_id
        WHERE status_name != 'Resolved'
    """)

    print("\nPending Complaints\n")

    for row in cursor.fetchall():
        print(f"Complaint ID: {row[0]}")
        print(f"Student ID: {row[1]}")
        print(f"Description: {row[2]}")
        print("-" * 40)

    conn.close()


#complaint statistics
def complaint_statistics():
    conn = connect_db()
    cursor = conn.cursor()

    # Total complaints
    cursor.execute("SELECT COUNT(*) FROM Complaints")
    total = cursor.fetchone()[0]

    # Pending complaints
    cursor.execute("""
        SELECT COUNT(*)
        FROM Complaints c
        JOIN Status s ON c.status_id = s.status_id
        WHERE s.status_name != 'Resolved'
    """)
    pending = cursor.fetchone()[0]

    # Resolved complaints
    cursor.execute("""
        SELECT COUNT(*)
        FROM Complaints c
        JOIN Status s ON c.status_id = s.status_id
        WHERE s.status_name = 'Resolved'
    """)
    resolved = cursor.fetchone()[0]

    # Most common category
    cursor.execute("""
        SELECT cat.category_name, COUNT(*) as total
        FROM Complaints c
        JOIN Categories cat ON c.category_id = cat.category_id
        GROUP BY cat.category_name
        ORDER BY total DESC
        LIMIT 1
    """)
    result = cursor.fetchone()

    if result:
        common_category = result[0]
    else:
        common_category = "None"

    print("\nComplaint Statistics")
    print("----------------------")
    print(f"Total Complaints : {total}")
    print(f"Pending          : {pending}")
    print(f"Resolved         : {resolved}")
    print(f"Most Common Type : {common_category}")
    print()    

