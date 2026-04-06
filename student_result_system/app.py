"""
Student Result Management System
Main Application Entry Point
Course: BCA | University: Chandigarh University
Student: NJABE NKWELLE | UID: 23BCA10820
"""

import os
import sqlite3
import hashlib
import secrets
from functools import wraps
from datetime import datetime

from flask import (
    Flask, render_template, request, redirect, url_for,
    session, flash, jsonify, make_response, g
)

# ---------------------------------------------------------------------------
# App Configuration
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", secrets.token_hex(32))
DATABASE = os.path.join(os.path.dirname(__file__), "database.db")

# ---------------------------------------------------------------------------
# Database Helpers
# ---------------------------------------------------------------------------

def get_db():
    """Get a database connection for the current request."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close the database connection at end of request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Initialize the database with schema and default admin."""
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")

    # Create tables
    db.executescript("""
        CREATE TABLE IF NOT EXISTS admin (
            admin_id    INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT    NOT NULL UNIQUE,
            password    TEXT    NOT NULL,
            created_at  TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS students (
            student_id  INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            class       TEXT    NOT NULL,
            roll_no     TEXT    NOT NULL UNIQUE,
            email       TEXT    NOT NULL UNIQUE,
            password    TEXT    NOT NULL,
            created_at  TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS results (
            result_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id  INTEGER NOT NULL,
            subject     TEXT    NOT NULL,
            marks       REAL    NOT NULL CHECK(marks >= 0 AND marks <= 100),
            grade       TEXT    NOT NULL,
            created_at  TEXT    DEFAULT (datetime('now')),
            FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
        );
    """)

    # Seed default admin (admin / admin123)
    hashed = hashlib.sha256("admin123".encode()).hexdigest()
    try:
        db.execute(
            "INSERT INTO admin (username, password) VALUES (?, ?)",
            ("admin", hashed),
        )
        db.commit()
    except sqlite3.IntegrityError:
        pass  # admin already exists

    db.close()


# ---------------------------------------------------------------------------
# Utility Functions
# ---------------------------------------------------------------------------

def hash_password(password: str) -> str:
    """Hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


def calculate_grade(marks: float) -> str:
    """Calculate grade from marks."""
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B+"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def login_required(role="any"):
    """Decorator to protect routes by role (admin or student)."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "user_id" not in session:
                flash("Please log in to access this page.", "warning")
                return redirect(url_for("login"))
            if role != "any" and session.get("role") != role:
                flash("You do not have permission to access this page.", "danger")
                return redirect(url_for("home"))
            return f(*args, **kwargs)
        return decorated_function
    return decorator


# ---------------------------------------------------------------------------
# Page Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    """Home page."""
    return render_template("home.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Unified login page for Admin and Student."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        role = request.form.get("role", "student")
        hashed = hash_password(password)
        db = get_db()

        if role == "admin":
            user = db.execute(
                "SELECT * FROM admin WHERE username = ? AND password = ?",
                (username, hashed),
            ).fetchone()
            if user:
                session["user_id"] = user["admin_id"]
                session["username"] = user["username"]
                session["role"] = "admin"
                flash("Welcome, Admin!", "success")
                return redirect(url_for("admin_dashboard"))
        else:
            # Students log in with roll_no
            user = db.execute(
                "SELECT * FROM students WHERE roll_no = ? AND password = ?",
                (username, hashed),
            ).fetchone()
            if user:
                session["user_id"] = user["student_id"]
                session["username"] = user["name"]
                session["role"] = "student"
                flash(f"Welcome, {user['name']}!", "success")
                return redirect(url_for("student_results"))

        flash("Invalid credentials. Please try again.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    """Log out current user."""
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))


# ---------------------------------------------------------------------------
# Admin Routes
# ---------------------------------------------------------------------------

@app.route("/admin/dashboard")
@login_required(role="admin")
def admin_dashboard():
    """Admin dashboard with overview statistics."""
    db = get_db()
    total_students = db.execute("SELECT COUNT(*) as c FROM students").fetchone()["c"]
    total_results = db.execute("SELECT COUNT(*) as c FROM results").fetchone()["c"]
    # Average marks
    avg = db.execute("SELECT AVG(marks) as a FROM results").fetchone()["a"]
    avg_marks = round(avg, 2) if avg else 0
    # Grade distribution
    grades = db.execute(
        "SELECT grade, COUNT(*) as count FROM results GROUP BY grade ORDER BY grade"
    ).fetchall()
    # Recent students
    recent_students = db.execute(
        "SELECT * FROM students ORDER BY created_at DESC LIMIT 5"
    ).fetchall()
    return render_template(
        "admin_dashboard.html",
        total_students=total_students,
        total_results=total_results,
        avg_marks=avg_marks,
        grades=grades,
        recent_students=recent_students,
    )


# --- Student CRUD ---

@app.route("/admin/students")
@login_required(role="admin")
def admin_students():
    """List all students."""
    db = get_db()
    search = request.args.get("search", "").strip()
    if search:
        students = db.execute(
            "SELECT * FROM students WHERE name LIKE ? OR roll_no LIKE ? OR email LIKE ? ORDER BY name",
            (f"%{search}%", f"%{search}%", f"%{search}%"),
        ).fetchall()
    else:
        students = db.execute("SELECT * FROM students ORDER BY name").fetchall()
    return render_template("admin_students.html", students=students, search=search)


@app.route("/admin/students/add", methods=["GET", "POST"])
@login_required(role="admin")
def add_student():
    """Add a new student."""
    if request.method == "POST":
        name = request.form["name"].strip()
        cls = request.form["class"].strip()
        roll_no = request.form["roll_no"].strip()
        email = request.form["email"].strip()
        password = hash_password(request.form["password"].strip())
        db = get_db()
        try:
            db.execute(
                "INSERT INTO students (name, class, roll_no, email, password) VALUES (?, ?, ?, ?, ?)",
                (name, cls, roll_no, email, password),
            )
            db.commit()
            flash(f"Student '{name}' added successfully.", "success")
            return redirect(url_for("admin_students"))
        except sqlite3.IntegrityError:
            flash("Roll number or email already exists.", "danger")
    return render_template("add_edit_student.html", student=None)


@app.route("/admin/students/edit/<int:student_id>", methods=["GET", "POST"])
@login_required(role="admin")
def edit_student(student_id):
    """Edit an existing student."""
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE student_id = ?", (student_id,)).fetchone()
    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("admin_students"))

    if request.method == "POST":
        name = request.form["name"].strip()
        cls = request.form["class"].strip()
        roll_no = request.form["roll_no"].strip()
        email = request.form["email"].strip()
        try:
            db.execute(
                "UPDATE students SET name=?, class=?, roll_no=?, email=? WHERE student_id=?",
                (name, cls, roll_no, email, student_id),
            )
            db.commit()
            flash(f"Student '{name}' updated successfully.", "success")
            return redirect(url_for("admin_students"))
        except sqlite3.IntegrityError:
            flash("Roll number or email already exists.", "danger")
    return render_template("add_edit_student.html", student=student)


@app.route("/admin/students/delete/<int:student_id>", methods=["POST"])
@login_required(role="admin")
def delete_student(student_id):
    """Delete a student and all associated results."""
    db = get_db()
    db.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
    db.commit()
    flash("Student deleted successfully.", "success")
    return redirect(url_for("admin_students"))


# --- Result CRUD ---

@app.route("/admin/results")
@login_required(role="admin")
def admin_results():
    """View all results with student info."""
    db = get_db()
    search = request.args.get("search", "").strip()
    if search:
        results = db.execute("""
            SELECT r.*, s.name, s.roll_no, s.class
            FROM results r
            JOIN students s ON r.student_id = s.student_id
            WHERE s.name LIKE ? OR s.roll_no LIKE ? OR r.subject LIKE ?
            ORDER BY s.name, r.subject
        """, (f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()
    else:
        results = db.execute("""
            SELECT r.*, s.name, s.roll_no, s.class
            FROM results r
            JOIN students s ON r.student_id = s.student_id
            ORDER BY s.name, r.subject
        """).fetchall()
    return render_template("admin_results.html", results=results, search=search)


@app.route("/admin/results/add", methods=["GET", "POST"])
@login_required(role="admin")
def add_result():
    """Add a result for a student."""
    db = get_db()
    students = db.execute("SELECT student_id, name, roll_no FROM students ORDER BY name").fetchall()

    if request.method == "POST":
        student_id = int(request.form["student_id"])
        subject = request.form["subject"].strip()
        marks = float(request.form["marks"])
        grade = calculate_grade(marks)
        db.execute(
            "INSERT INTO results (student_id, subject, marks, grade) VALUES (?, ?, ?, ?)",
            (student_id, subject, marks, grade),
        )
        db.commit()
        flash(f"Result added: {subject} — {marks} marks ({grade}).", "success")
        return redirect(url_for("admin_results"))
    return render_template("add_edit_result.html", students=students, result=None)


@app.route("/admin/results/edit/<int:result_id>", methods=["GET", "POST"])
@login_required(role="admin")
def edit_result(result_id):
    """Edit an existing result."""
    db = get_db()
    result = db.execute("SELECT * FROM results WHERE result_id = ?", (result_id,)).fetchone()
    students = db.execute("SELECT student_id, name, roll_no FROM students ORDER BY name").fetchall()
    if not result:
        flash("Result not found.", "danger")
        return redirect(url_for("admin_results"))

    if request.method == "POST":
        student_id = int(request.form["student_id"])
        subject = request.form["subject"].strip()
        marks = float(request.form["marks"])
        grade = calculate_grade(marks)
        db.execute(
            "UPDATE results SET student_id=?, subject=?, marks=?, grade=? WHERE result_id=?",
            (student_id, subject, marks, grade, result_id),
        )
        db.commit()
        flash("Result updated successfully.", "success")
        return redirect(url_for("admin_results"))
    return render_template("add_edit_result.html", students=students, result=result)


@app.route("/admin/results/delete/<int:result_id>", methods=["POST"])
@login_required(role="admin")
def delete_result(result_id):
    """Delete a result entry."""
    db = get_db()
    db.execute("DELETE FROM results WHERE result_id = ?", (result_id,))
    db.commit()
    flash("Result deleted successfully.", "success")
    return redirect(url_for("admin_results"))


# ---------------------------------------------------------------------------
# Student Routes
# ---------------------------------------------------------------------------

@app.route("/student/results")
@login_required(role="student")
def student_results():
    """Student views their own results."""
    db = get_db()
    student = db.execute(
        "SELECT * FROM students WHERE student_id = ?", (session["user_id"],)
    ).fetchone()
    results = db.execute(
        "SELECT * FROM results WHERE student_id = ? ORDER BY subject",
        (session["user_id"],),
    ).fetchall()

    # Calculate summary
    total_marks = sum(r["marks"] for r in results)
    total_subjects = len(results)
    percentage = round(total_marks / total_subjects, 2) if total_subjects > 0 else 0
    overall_grade = calculate_grade(percentage)

    return render_template(
        "student_results.html",
        student=student,
        results=results,
        total_marks=total_marks,
        total_subjects=total_subjects,
        percentage=percentage,
        overall_grade=overall_grade,
    )


# ---------------------------------------------------------------------------
# REST API Endpoints
# ---------------------------------------------------------------------------

@app.route("/api/students", methods=["GET"])
@login_required(role="admin")
def api_get_students():
    """GET all students."""
    db = get_db()
    students = db.execute("SELECT student_id, name, class, roll_no, email FROM students").fetchall()
    return jsonify([dict(s) for s in students])


@app.route("/api/students/<int:student_id>", methods=["GET"])
@login_required()
def api_get_student(student_id):
    """GET a single student."""
    db = get_db()
    student = db.execute(
        "SELECT student_id, name, class, roll_no, email FROM students WHERE student_id = ?",
        (student_id,),
    ).fetchone()
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(dict(student))


@app.route("/api/results/<int:student_id>", methods=["GET"])
@login_required()
def api_get_results(student_id):
    """GET results for a student."""
    db = get_db()
    results = db.execute(
        "SELECT * FROM results WHERE student_id = ? ORDER BY subject",
        (student_id,),
    ).fetchall()
    data = [dict(r) for r in results]
    total = sum(r["marks"] for r in data)
    count = len(data)
    percentage = round(total / count, 2) if count else 0
    return jsonify({
        "results": data,
        "summary": {
            "total_marks": total,
            "total_subjects": count,
            "percentage": percentage,
            "overall_grade": calculate_grade(percentage),
        },
    })


@app.route("/api/analytics", methods=["GET"])
@login_required(role="admin")
def api_analytics():
    """GET analytics data for charts."""
    db = get_db()
    # Grade distribution
    grades = db.execute(
        "SELECT grade, COUNT(*) as count FROM results GROUP BY grade ORDER BY grade"
    ).fetchall()
    # Subject-wise average
    subjects = db.execute(
        "SELECT subject, ROUND(AVG(marks), 2) as avg_marks FROM results GROUP BY subject ORDER BY subject"
    ).fetchall()
    # Pass/Fail ratio
    total = db.execute("SELECT COUNT(*) as c FROM results").fetchone()["c"]
    passed = db.execute("SELECT COUNT(*) as c FROM results WHERE marks >= 40").fetchone()["c"]
    return jsonify({
        "grade_distribution": [dict(g) for g in grades],
        "subject_averages": [dict(s) for s in subjects],
        "pass_fail": {"passed": passed, "failed": total - passed, "total": total},
    })


# ---------------------------------------------------------------------------
# PDF Generation (Bonus Feature)
# ---------------------------------------------------------------------------

@app.route("/student/results/pdf")
@login_required(role="student")
def student_results_pdf():
    """Generate PDF of student results."""
    from fpdf import FPDF

    db = get_db()
    student = db.execute(
        "SELECT * FROM students WHERE student_id = ?", (session["user_id"],)
    ).fetchone()
    results = db.execute(
        "SELECT * FROM results WHERE student_id = ? ORDER BY subject",
        (session["user_id"],),
    ).fetchall()

    total_marks = sum(r["marks"] for r in results)
    total_subjects = len(results)
    percentage = round(total_marks / total_subjects, 2) if total_subjects else 0
    overall_grade = calculate_grade(percentage)

    # Build PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Student Result Management System", ln=True, align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, "Chandigarh University", ln=True, align="C")
    pdf.ln(10)

    # Student Info
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Student Information", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, f"Name: {student['name']}", ln=True)
    pdf.cell(0, 7, f"Roll No: {student['roll_no']}", ln=True)
    pdf.cell(0, 7, f"Class: {student['class']}", ln=True)
    pdf.cell(0, 7, f"Email: {student['email']}", ln=True)
    pdf.ln(5)

    # Results Table
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Results", ln=True)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(20, 8, "#", border=1, align="C")
    pdf.cell(80, 8, "Subject", border=1, align="C")
    pdf.cell(40, 8, "Marks", border=1, align="C")
    pdf.cell(40, 8, "Grade", border=1, align="C")
    pdf.ln()

    pdf.set_font("Helvetica", "", 11)
    for i, r in enumerate(results, 1):
        pdf.cell(20, 8, str(i), border=1, align="C")
        pdf.cell(80, 8, r["subject"], border=1)
        pdf.cell(40, 8, str(r["marks"]), border=1, align="C")
        pdf.cell(40, 8, r["grade"], border=1, align="C")
        pdf.ln()

    # Summary
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, f"Total Marks: {total_marks} / {total_subjects * 100}", ln=True)
    pdf.cell(0, 8, f"Percentage: {percentage}%", ln=True)
    pdf.cell(0, 8, f"Overall Grade: {overall_grade}", ln=True)
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.cell(0, 6, f"Generated on {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}", ln=True, align="C")

    response = make_response(pdf.output())
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"attachment; filename=result_{student['roll_no']}.pdf"
    return response


@app.route("/admin/results/pdf/<int:student_id>")
@login_required(role="admin")
def admin_student_pdf(student_id):
    """Admin generates PDF for any student."""
    from fpdf import FPDF

    db = get_db()
    student = db.execute("SELECT * FROM students WHERE student_id = ?", (student_id,)).fetchone()
    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("admin_results"))

    results = db.execute(
        "SELECT * FROM results WHERE student_id = ? ORDER BY subject", (student_id,)
    ).fetchall()

    total_marks = sum(r["marks"] for r in results)
    total_subjects = len(results)
    percentage = round(total_marks / total_subjects, 2) if total_subjects else 0
    overall_grade = calculate_grade(percentage)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Student Result Management System", ln=True, align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, "Chandigarh University", ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Student Information", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, f"Name: {student['name']}", ln=True)
    pdf.cell(0, 7, f"Roll No: {student['roll_no']}", ln=True)
    pdf.cell(0, 7, f"Class: {student['class']}", ln=True)
    pdf.cell(0, 7, f"Email: {student['email']}", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Results", ln=True)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(20, 8, "#", border=1, align="C")
    pdf.cell(80, 8, "Subject", border=1, align="C")
    pdf.cell(40, 8, "Marks", border=1, align="C")
    pdf.cell(40, 8, "Grade", border=1, align="C")
    pdf.ln()
    pdf.set_font("Helvetica", "", 11)
    for i, r in enumerate(results, 1):
        pdf.cell(20, 8, str(i), border=1, align="C")
        pdf.cell(80, 8, r["subject"], border=1)
        pdf.cell(40, 8, str(r["marks"]), border=1, align="C")
        pdf.cell(40, 8, r["grade"], border=1, align="C")
        pdf.ln()
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, f"Total Marks: {total_marks} / {total_subjects * 100}", ln=True)
    pdf.cell(0, 8, f"Percentage: {percentage}%", ln=True)
    pdf.cell(0, 8, f"Overall Grade: {overall_grade}", ln=True)
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.cell(0, 6, f"Generated on {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}", ln=True, align="C")

    response = make_response(pdf.output())
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"attachment; filename=result_{student['roll_no']}.pdf"
    return response


# ---------------------------------------------------------------------------
# Search by Roll Number (Bonus — public endpoint)
# ---------------------------------------------------------------------------

@app.route("/search", methods=["GET", "POST"])
def search_results():
    """Public page: search results by roll number."""
    student = None
    results = []
    summary = {}

    if request.method == "POST":
        roll_no = request.form.get("roll_no", "").strip()
        db = get_db()
        student = db.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,)).fetchone()
        if student:
            results = db.execute(
                "SELECT * FROM results WHERE student_id = ? ORDER BY subject",
                (student["student_id"],),
            ).fetchall()
            total = sum(r["marks"] for r in results)
            count = len(results)
            pct = round(total / count, 2) if count else 0
            summary = {
                "total_marks": total,
                "total_subjects": count,
                "percentage": pct,
                "overall_grade": calculate_grade(pct),
            }
        else:
            flash("No student found with that roll number.", "warning")

    return render_template("search_results.html", student=student, results=results, summary=summary)


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5050, use_reloader=False)
