"""
Seed script — populates the database with sample students and results for demo purposes.
"""
import sqlite3
import hashlib
import os

DATABASE = os.path.join(os.path.dirname(__file__), "database.db")


def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def seed():
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")

    # Sample students
    students = [
        ("NJABE NKWELLE", "BCA 3rd Year", "23BCA10820", "njabe@cu.edu", hash_password("student123")),
        ("Rahul Sharma", "BCA 3rd Year", "23BCA10821", "rahul@cu.edu", hash_password("student123")),
        ("Priya Singh", "BCA 2nd Year", "24BCA10101", "priya@cu.edu", hash_password("student123")),
        ("Amit Kumar", "BCA 3rd Year", "23BCA10822", "amit@cu.edu", hash_password("student123")),
        ("Sara Williams", "BCA 2nd Year", "24BCA10102", "sara@cu.edu", hash_password("student123")),
    ]

    for s in students:
        try:
            db.execute("INSERT INTO students (name, class, roll_no, email, password) VALUES (?,?,?,?,?)", s)
        except sqlite3.IntegrityError:
            pass

    db.commit()

    # Get student IDs
    rows = db.execute("SELECT student_id, roll_no FROM students").fetchall()
    id_map = {r[1]: r[0] for r in rows}

    # Sample results (subject, marks) for each student
    subjects_marks = {
        "23BCA10820": [("Mathematics", 85), ("Data Structures", 78), ("Python Programming", 92),
                       ("Database Systems", 88), ("Web Technologies", 74), ("Operating Systems", 81)],
        "23BCA10821": [("Mathematics", 72), ("Data Structures", 65), ("Python Programming", 80),
                       ("Database Systems", 70), ("Web Technologies", 68), ("Operating Systems", 75)],
        "24BCA10101": [("Mathematics", 90), ("Data Structures", 88), ("Python Programming", 95),
                       ("Database Systems", 82), ("Web Technologies", 91), ("Operating Systems", 87)],
        "23BCA10822": [("Mathematics", 55), ("Data Structures", 48), ("Python Programming", 62),
                       ("Database Systems", 58), ("Web Technologies", 45), ("Operating Systems", 52)],
        "24BCA10102": [("Mathematics", 96), ("Data Structures", 91), ("Python Programming", 98),
                       ("Database Systems", 94), ("Web Technologies", 89), ("Operating Systems", 93)],
    }

    def grade(marks):
        if marks >= 90: return "A+"
        if marks >= 80: return "A"
        if marks >= 70: return "B+"
        if marks >= 60: return "B"
        if marks >= 50: return "C"
        if marks >= 40: return "D"
        return "F"

    for roll_no, subs in subjects_marks.items():
        sid = id_map.get(roll_no)
        if not sid:
            continue
        for subj, marks in subs:
            try:
                db.execute(
                    "INSERT INTO results (student_id, subject, marks, grade) VALUES (?,?,?,?)",
                    (sid, subj, marks, grade(marks)),
                )
            except Exception:
                pass

    db.commit()
    db.close()
    print("Database seeded successfully with sample data!")


if __name__ == "__main__":
    seed()
