"""
Generate a professional PowerPoint presentation for the Student Result Management System.
Requires: pip install python-pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

OUTPUT = os.path.join(os.path.dirname(__file__), "reports", "SRMS_Presentation.pptx")

# Brand colours
PRIMARY = RGBColor(0x43, 0x61, 0xEE)
SECONDARY = RGBColor(0x3F, 0x37, 0xC9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x21, 0x25, 0x29)
GRAY = RGBColor(0x6C, 0x75, 0x7D)
SUCCESS = RGBColor(0x2E, 0xC4, 0xB6)
DANGER = RGBColor(0xE6, 0x39, 0x46)


def add_background(slide, color=PRIMARY):
    """Set solid background color for a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title_slide(prs):
    """Slide 1: Title Slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    add_background(slide, PRIMARY)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8.4), Inches(1.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Student Result Management System"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    txBox2 = slide.shapes.add_textbox(Inches(1.5), Inches(3.2), Inches(7), Inches(2))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for line in [
        "BCA Project Presentation",
        "",
        "NJABE NKWELLE | UID: 23BCA10820",
        "Chandigarh University",
        "March 2026",
    ]:
        p = tf2.add_paragraph() if tf2.paragraphs[0].text else tf2.paragraphs[0]
        if tf2.paragraphs[0].text:
            p = tf2.add_paragraph()
        p.text = line
        p.font.size = Pt(18) if line else Pt(10)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER


def content_slide(prs, title, bullets, note=""):
    """Helper: create a white slide with title and bullet points."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title bar
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY
    shape.line.fill.background()
    tf = shape.text_frame
    tf.margin_left = Inches(0.5)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Bullets
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8.4), Inches(5))
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = bullet
        p.font.size = Pt(16)
        p.font.color.rgb = DARK
        p.space_after = Pt(8)
        p.level = 0

    if note:
        p = tf.add_paragraph()
        p.text = note
        p.font.size = Pt(12)
        p.font.color.rgb = GRAY
        p.font.italic = True

    return slide


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # --- Slide 1: Title ---
    add_title_slide(prs)

    # --- Slide 2: Introduction ---
    content_slide(prs, "Introduction", [
        "A web-based Student Result Management System (SRMS)",
        "Replaces manual, paper-based result handling",
        "Built for Chandigarh University as a BCA capstone project",
        "Provides role-based access for Admins and Students",
        "Key goal: Efficiency, accuracy, and accessibility",
    ])

    # --- Slide 3: Problem Statement ---
    content_slide(prs, "Problem Statement", [
        "Manual result systems are error-prone and slow",
        "Students face delays in accessing their results",
        "No centralized platform for result management",
        "Lack of analytics and performance visualization",
        "Paper records are vulnerable to loss and tampering",
        "Scalability issues with growing student population",
    ])

    # --- Slide 4: Objectives ---
    content_slide(prs, "Objectives", [
        "Build a secure web platform with role-based authentication",
        "Implement full CRUD for students and results",
        "Automate grade calculation (A+ to F scale)",
        "Enable students to view results online securely",
        "Provide PDF report download functionality",
        "Implement search-by-roll-number feature",
        "Create visual analytics with interactive charts",
        "Ensure responsive design for all devices",
    ])

    # --- Slide 5: System Architecture ---
    content_slide(prs, "System Architecture", [
        "3-Tier Architecture: Presentation | Application | Data",
        "",
        "PRESENTATION TIER:",
        "  HTML5 / CSS3 / JavaScript (Jinja2 Templates)",
        "",
        "APPLICATION TIER:",
        "  Python Flask (Routes, Controllers, Auth Middleware)",
        "",
        "DATA TIER:",
        "  SQLite Database (Students, Results, Admin tables)",
        "",
        "Design Pattern: MVC (Model-View-Controller)",
    ])

    # --- Slide 6: ER Diagram ---
    content_slide(prs, "ER Diagram", [
        "Three entities: Admin, Students, Results",
        "",
        "ADMIN: admin_id (PK), username, password",
        "STUDENTS: student_id (PK), name, class, roll_no (UQ), email (UQ), password",
        "RESULTS: result_id (PK), student_id (FK), subject, marks, grade",
        "",
        "Relationships:",
        "  One Student  -->  Many Results (1:N)",
        "  CASCADE DELETE: Deleting student removes all results",
        "  Admin table is independent (system management)",
    ])

    # --- Slide 7: Modules ---
    content_slide(prs, "Modules — Admin & Student", [
        "ADMIN MODULE:",
        "  Dashboard with statistics and analytics charts",
        "  Add / Edit / Delete student records",
        "  Add / Edit / Delete result entries",
        "  Generate PDF reports for any student",
        "  Search and filter records",
        "",
        "STUDENT MODULE:",
        "  Secure login with roll number",
        "  View personal results with summary",
        "  See total marks, percentage, and overall grade",
        "  Download result as PDF",
        "  View performance bar chart",
    ])

    # --- Slide 8: Technologies Used ---
    content_slide(prs, "Technologies Used", [
        "Backend:    Python 3.10+  |  Flask 3.0",
        "Database:   SQLite 3.x (zero-config, serverless)",
        "Frontend:   HTML5, CSS3, Vanilla JavaScript",
        "Charts:     Chart.js 4.4 (doughnut + bar charts)",
        "PDF:        FPDF2 library for report generation",
        "Auth:       Session-based, SHA-256 password hashing",
        "API:        RESTful endpoints (JSON responses)",
        "Design:     Custom CSS, fully responsive (mobile-first)",
    ])

    # --- Slide 9: Implementation Highlights ---
    content_slide(prs, "Implementation", [
        "Role-based login_required decorator for route protection",
        "Automatic grade calculation on result entry",
        "Live grade preview on the add/edit result form",
        "Chart.js renders analytics via /api/analytics endpoint",
        "FPDF2 generates formatted PDF with tables and summary",
        "Public search page (no login needed) for result lookup",
        "Flash messaging system for user feedback",
        "Responsive CSS Grid and Flexbox layouts",
    ])

    # --- Slide 10: Screenshots ---
    content_slide(prs, "Screenshots", [
        "[Screenshot 1] Home page with feature cards and CTA buttons",
        "[Screenshot 2] Login page with Student/Admin role toggle",
        "[Screenshot 3] Admin Dashboard — stats, charts, recent students",
        "[Screenshot 4] Manage Students — table with search, edit, delete",
        "[Screenshot 5] Add Result — form with live grade preview",
        "[Screenshot 6] Student Results — summary cards + bar chart",
        "[Screenshot 7] PDF Report — downloadable result document",
    ], note="Replace placeholders with actual screenshots for final presentation")

    # --- Slide 11: Results ---
    content_slide(prs, "Results & Testing", [
        "All 15 test cases passed successfully",
        "Admin CRUD operations work correctly",
        "Grade calculation is accurate across all ranges",
        "PDF generation produces clean, formatted output",
        "Analytics charts render with real-time data",
        "Responsive layout verified on mobile viewports",
        "Browser compatibility: Chrome, Firefox, Edge, Safari",
        "Average page load time: < 500ms",
    ])

    # --- Slide 12: Conclusion ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, PRIMARY)

    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(1), Inches(8.4), Inches(1))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "Conclusion & Future Scope"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(8.4), Inches(4.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    conclusions = [
        "Successfully built a complete Student Result Management System",
        "Demonstrates full-stack development proficiency",
        "System is functional, secure, and user-friendly",
        "",
        "Future Enhancements:",
        "  Email notifications for result publication",
        "  Semester-wise result organization",
        "  Bulk data import via CSV/Excel",
        "  PostgreSQL migration for production scale",
        "  Two-factor authentication (2FA)",
        "",
        "Thank You!",
    ]
    for i, line in enumerate(conclusions):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.text = line
        p.font.size = Pt(18) if line == "Thank You!" else Pt(16)
        p.font.bold = line == "Thank You!" or line.startswith("Future")
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.LEFT if line else PP_ALIGN.LEFT
        p.space_after = Pt(4)

    # Save
    prs.save(OUTPUT)
    print(f"Presentation saved to: {OUTPUT}")


if __name__ == "__main__":
    build_presentation()
