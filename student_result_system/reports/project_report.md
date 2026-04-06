# STUDENT RESULT MANAGEMENT SYSTEM

---

**A Project Report**

Submitted in partial fulfillment of the requirements for the degree of

**Bachelor of Computer Applications (BCA)**

---

**Submitted by:**
**NJABE NKWELLE**
**University ID: 23BCA10820**

**Under the guidance of:**
[Faculty Name]
Department of Computer Science & Engineering

---

**CHANDIGARH UNIVERSITY**
NH-95, Ludhiana - Chandigarh State Hwy, Punjab 140413

**March 2026**

---

## CERTIFICATE

This is to certify that the project report entitled **"Student Result Management System"** submitted by **NJABE NKWELLE** (UID: 23BCA10820) is a bonafide work carried out under the supervision of the Department of Computer Science & Engineering, Chandigarh University, in partial fulfillment of the requirements for the degree of **Bachelor of Computer Applications (BCA)**.

| | |
|---|---|
| **Supervisor Signature** | **Head of Department** |
| ________________________ | ________________________ |
| Date: __________________ | Date: __________________ |

---

## ACKNOWLEDGEMENT

I would like to express my sincere gratitude to **Chandigarh University** for providing an excellent academic environment and the opportunity to undertake this project.

I am deeply thankful to my project guide and faculty members of the Department of Computer Science & Engineering for their constant guidance, encouragement, and support throughout the development of this project.

I also extend my gratitude to my family and friends who have been a source of motivation and support during the entire course of this work.

Finally, I thank all the individuals who directly or indirectly contributed to the successful completion of this project.

**NJABE NKWELLE**
UID: 23BCA10820

---

## ABSTRACT

The **Student Result Management System (SRMS)** is a web-based application designed to streamline the process of managing, storing, and retrieving student academic results. The system addresses the inefficiencies associated with manual result management by providing a centralized digital platform accessible to both administrators and students.

The application is built using **Python Flask** as the backend framework, **SQLite** as the database engine, and **HTML/CSS/JavaScript** for the frontend interface. It implements a role-based access control system with two primary user types: **Administrators** and **Students**. Administrators can perform full CRUD (Create, Read, Update, Delete) operations on student records and results, while students can securely log in to view their individual results.

Key features include automatic grade calculation, PDF report generation, result search by roll number, and interactive performance analytics with visual charts. The system employs SHA-256 password hashing for authentication security and follows the MVC (Model-View-Controller) architectural pattern for clean code organization.

**Keywords:** Student Result Management, Web Application, Flask, SQLite, CRUD Operations, Authentication, PDF Generation, Analytics

---

## 1. INTRODUCTION

### 1.1 Background

In the modern educational landscape, managing student academic records efficiently is a critical requirement for educational institutions. Traditional paper-based systems for recording and distributing student results are prone to errors, time-consuming, and lack scalability. The need for a digital, centralized system that can handle result management operations efficiently has become increasingly apparent.

### 1.2 Problem Statement

Educational institutions, particularly at the university level, face several challenges in result management:

- **Manual Entry Errors:** Paper-based systems are susceptible to human errors during data entry and transcription.
- **Delayed Result Access:** Students often have to wait for physical notice boards or printed result sheets.
- **Lack of Analytics:** Manual systems do not provide performance analytics or trends.
- **Security Concerns:** Paper records can be easily tampered with or lost.
- **Scalability Issues:** As student numbers grow, manual management becomes increasingly impractical.

### 1.3 Proposed Solution

The Student Result Management System (SRMS) addresses these challenges by providing a web-based platform that automates result management. The system offers role-based access for administrators and students, automatic grade computation, PDF report generation, and data visualization through interactive charts.

### 1.4 Organization of Report

This report is organized as follows: Section 2 outlines the project objectives. Section 3 discusses the scope. Section 4 presents the literature review. Section 5 covers system analysis. Section 6 details system design with ER diagrams and DFDs. Section 7 describes implementation. Section 8 addresses testing. Section 9 presents results and discussion. Section 10 concludes the report, and Section 11 suggests future enhancements.

---

## 2. OBJECTIVES OF THE PROJECT

The primary objectives of the Student Result Management System are:

1. **Develop a secure web-based platform** for managing student academic results with role-based authentication for administrators and students.

2. **Implement complete CRUD operations** enabling administrators to add, view, edit, and delete student records and result entries.

3. **Automate grade calculation** based on marks scored, using a predefined grading scale (A+ to F).

4. **Provide student self-service access** allowing students to securely log in using their roll number and view their own results.

5. **Generate downloadable PDF reports** containing detailed result information for individual students.

6. **Implement result search functionality** enabling quick lookup of results by roll number without requiring authentication.

7. **Create visual performance analytics** through interactive charts showing grade distribution and subject-wise performance.

8. **Ensure data integrity and security** through password hashing, input validation, and session management.

9. **Build a responsive user interface** that works seamlessly across desktop and mobile devices.

10. **Follow software engineering best practices** including modular code structure, separation of concerns, and clean architecture.

---

## 3. SCOPE OF THE PROJECT

### 3.1 In Scope

- User authentication with role-based access (Admin and Student)
- Student record management (Add, Edit, Delete, View)
- Result record management with automatic grade calculation
- PDF result report generation
- Public result search by roll number
- Dashboard with statistics and analytics charts
- Responsive web interface
- RESTful API endpoints for data access

### 3.2 Out of Scope

- Multi-institution support
- Email notification system
- Real-time chat or messaging
- Payment gateway integration
- Mobile native application
- Advanced reporting (semester-wise, year-wise trends)

### 3.3 Target Users

| User Type | Description |
|-----------|-------------|
| **Administrator** | Faculty or staff responsible for managing student data and entering results |
| **Student** | Enrolled students who need to view their academic results |
| **Public Users** | Anyone who wishes to search for results using a roll number |

---

## 4. LITERATURE REVIEW

### 4.1 Existing Systems

Several student result management solutions exist in the market:

1. **University ERP Systems** (e.g., SAP for Higher Education): Enterprise-grade solutions offering comprehensive management but are expensive and complex to deploy.

2. **Open-source LMS platforms** (e.g., Moodle): While they offer grade management modules, they are primarily designed for learning management and may be overkill for simple result management.

3. **Custom PHP/MySQL systems**: Many institutions develop in-house systems using PHP and MySQL. While functional, these often lack modern UI/UX and security best practices.

### 4.2 Technology Review

| Technology | Purpose | Justification |
|-----------|---------|---------------|
| **Python Flask** | Backend Framework | Lightweight, flexible, and excellent for rapid development with extensive documentation |
| **SQLite** | Database | Zero-configuration, serverless, self-contained — ideal for small-to-medium applications |
| **HTML5/CSS3** | Frontend Markup & Styling | Universal web standards with broad browser support |
| **JavaScript** | Client-side Interactivity | Dynamic content, form validation, and chart rendering |
| **Chart.js** | Data Visualization | Open-source, responsive chart library with simple API |
| **FPDF2** | PDF Generation | Lightweight Python library for generating PDF documents |

### 4.3 Comparative Analysis

The proposed system differentiates itself by:
- Using a modern Python-based stack instead of legacy PHP
- Providing built-in analytics and visualization
- Offering PDF generation as a core feature
- Implementing a clean, responsive UI without relying on heavy frontend frameworks
- Supporting RESTful API endpoints for future extensibility

---

## 5. SYSTEM ANALYSIS

### 5.1 Requirement Analysis

#### 5.1.1 Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-01 | Admin login with username and password | High |
| FR-02 | Student login with roll number and password | High |
| FR-03 | Add new student records | High |
| FR-04 | Edit existing student records | High |
| FR-05 | Delete student records (cascade delete results) | High |
| FR-06 | Add result entries with automatic grade calculation | High |
| FR-07 | Edit result entries | High |
| FR-08 | Delete result entries | High |
| FR-09 | Student views own results with summary | High |
| FR-10 | Search results by roll number (public) | Medium |
| FR-11 | Generate PDF result report | Medium |
| FR-12 | Dashboard with analytics charts | Medium |
| FR-13 | Calculate total, percentage, and overall grade | High |

#### 5.1.2 Non-Functional Requirements

| ID | Requirement | Description |
|----|-------------|-------------|
| NFR-01 | Security | SHA-256 password hashing, session-based authentication |
| NFR-02 | Performance | Page load time < 2 seconds |
| NFR-03 | Usability | Intuitive interface requiring no training |
| NFR-04 | Compatibility | Works on Chrome, Firefox, Safari, Edge |
| NFR-05 | Responsiveness | Adapts to screen sizes from 320px to 1920px |

### 5.2 Feasibility Study

#### Technical Feasibility
All technologies used (Python, Flask, SQLite, HTML/CSS/JS) are mature, well-documented, and freely available. The development environment requires only Python 3.8+ installed on the system.

#### Operational Feasibility
The system's intuitive interface ensures that administrators with basic computer literacy can operate it. Students simply need a web browser to access their results.

#### Economic Feasibility
The entire technology stack is open-source and free. No licensing costs are involved. Hosting can be done on any basic server or cloud platform at minimal cost.

---

## 6. SYSTEM DESIGN

### 6.1 System Architecture

The application follows a **3-tier architecture**:

```
┌──────────────────────────────────────────┐
│            PRESENTATION TIER              │
│     (HTML/CSS/JavaScript Templates)       │
├──────────────────────────────────────────┤
│            APPLICATION TIER               │
│        (Flask Routes & Controllers)       │
│     - Authentication Middleware           │
│     - Grade Calculation Logic             │
│     - PDF Generation Module               │
├──────────────────────────────────────────┤
│              DATA TIER                    │
│          (SQLite Database)                │
│     - Students Table                      │
│     - Results Table                       │
│     - Admin Table                         │
└──────────────────────────────────────────┘
```

### 6.2 ER Diagram

```
┌─────────────────┐         ┌─────────────────┐
│     ADMIN       │         │    STUDENTS      │
├─────────────────┤         ├─────────────────┤
│ admin_id (PK)   │         │ student_id (PK) │
│ username        │         │ name            │
│ password        │         │ class           │
│ created_at      │         │ roll_no (UQ)    │
└─────────────────┘         │ email (UQ)      │
                            │ password        │
                            │ created_at      │
                            └────────┬────────┘
                                     │
                                     │ 1 : N
                                     │
                            ┌────────┴────────┐
                            │    RESULTS       │
                            ├─────────────────┤
                            │ result_id (PK)  │
                            │ student_id (FK) │
                            │ subject         │
                            │ marks           │
                            │ grade           │
                            │ created_at      │
                            └─────────────────┘
```

**Relationships:**
- One Student can have Many Results (1:N)
- Admin table is independent (manages the system)
- CASCADE DELETE: Deleting a student removes all associated results

### 6.3 Data Flow Diagram (DFD)

#### Level 0 — Context Diagram

```
                    ┌─────────┐
    Login ─────────>│         │──────── View Results
    Credentials     │  SRMS   │         Result Data
                    │ System  │
    CRUD ──────────>│         │──────── Reports / PDFs
    Operations      └─────────┘
         ^               │
         │               v
    ┌─────────┐    ┌──────────┐
    │  Admin  │    │  Student │
    └─────────┘    └──────────┘
```

#### Level 1 — DFD

```
┌───────┐     ┌──────────────┐     ┌──────────────┐
│ Admin │────>│ 1.0 Auth     │────>│ 2.0 Manage   │
│       │     │   Module     │     │  Students    │
└───────┘     └──────────────┘     └──────┬───────┘
                                          │
┌───────┐     ┌──────────────┐     ┌──────┴───────┐
│Student│────>│ 1.0 Auth     │────>│ 3.0 Manage   │
│       │     │   Module     │     │  Results     │
└───────┘     └──────────────┘     └──────┬───────┘
                                          │
                                   ┌──────┴───────┐
                                   │ 4.0 Generate │
                                   │   Reports    │
                                   └──────────────┘
```

### 6.4 Database Schema

```sql
-- Admin Table
CREATE TABLE admin (
    admin_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    username    TEXT    NOT NULL UNIQUE,
    password    TEXT    NOT NULL,
    created_at  TEXT    DEFAULT (datetime('now'))
);

-- Students Table
CREATE TABLE students (
    student_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    class       TEXT    NOT NULL,
    roll_no     TEXT    NOT NULL UNIQUE,
    email       TEXT    NOT NULL UNIQUE,
    password    TEXT    NOT NULL,
    created_at  TEXT    DEFAULT (datetime('now'))
);

-- Results Table
CREATE TABLE results (
    result_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id  INTEGER NOT NULL,
    subject     TEXT    NOT NULL,
    marks       REAL    NOT NULL CHECK(marks >= 0 AND marks <= 100),
    grade       TEXT    NOT NULL,
    created_at  TEXT    DEFAULT (datetime('now')),
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);
```

---

## 7. IMPLEMENTATION DETAILS

### 7.1 Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Language | Python | 3.10+ |
| Backend Framework | Flask | 3.0.0 |
| Database | SQLite | 3.x |
| Frontend | HTML5, CSS3, JavaScript | — |
| Chart Library | Chart.js | 4.4.0 |
| PDF Library | FPDF2 | 2.7.6 |
| Authentication | Session-based with SHA-256 hashing | — |

### 7.2 Project Structure

```
student_result_system/
├── app.py                    # Main application (routes, controllers, models)
├── seed_data.py              # Database seeding script
├── requirements.txt          # Python dependencies
├── database.db               # SQLite database (auto-created)
├── static/
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   ├── js/                   # JavaScript files
│   └── images/               # Image assets
├── templates/
│   ├── base.html             # Base template with navbar and footer
│   ├── home.html             # Landing page
│   ├── login.html            # Unified login page
│   ├── admin_dashboard.html  # Admin dashboard with charts
│   ├── admin_students.html   # Student management page
│   ├── admin_results.html    # Result management page
│   ├── add_edit_student.html # Add/Edit student form
│   ├── add_edit_result.html  # Add/Edit result form
│   ├── student_results.html  # Student result view
│   └── search_results.html   # Public result search
└── reports/
    └── project_report.md     # This report
```

### 7.3 Key Implementation Details

#### 7.3.1 Authentication System

The system implements session-based authentication with role differentiation:

```python
def login_required(role="any"):
    """Decorator to protect routes by role (admin or student)."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "user_id" not in session:
                flash("Please log in.", "warning")
                return redirect(url_for("login"))
            if role != "any" and session.get("role") != role:
                flash("Access denied.", "danger")
                return redirect(url_for("home"))
            return f(*args, **kwargs)
        return decorated_function
    return decorator
```

#### 7.3.2 Automatic Grade Calculation

Grades are automatically computed based on a predefined scale:

| Marks Range | Grade |
|-------------|-------|
| 90 – 100 | A+ |
| 80 – 89 | A |
| 70 – 79 | B+ |
| 60 – 69 | B |
| 50 – 59 | C |
| 40 – 49 | D |
| 0 – 39 | F |

#### 7.3.3 REST API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/students` | List all students | Admin |
| GET | `/api/students/<id>` | Get student details | Any |
| GET | `/api/results/<student_id>` | Get results with summary | Any |
| GET | `/api/analytics` | Analytics data (grades, averages) | Admin |

#### 7.3.4 PDF Generation

The system uses the FPDF2 library to generate professional result PDFs containing student information, subject-wise results table, and performance summary.

### 7.4 Screenshots

#### Screenshot 1: Home Page
*[The home page displays the system title, a brief description, and navigation options for Login and Search. Feature cards highlight the system's capabilities.]*

#### Screenshot 2: Login Page
*[The login page features a role toggle (Student/Admin) and input fields for credentials. The form dynamically adjusts labels based on the selected role.]*

#### Screenshot 3: Admin Dashboard
*[The dashboard displays statistics cards (total students, results, average marks), quick action buttons, analytics charts (grade distribution pie chart and subject-average bar chart), and a list of recently added students.]*

#### Screenshot 4: Student Management
*[The student management page shows a searchable table of all students with columns for name, roll number, class, email, and action buttons (Edit, PDF, Delete).]*

#### Screenshot 5: Add/Edit Result
*[The result form includes a student dropdown selector, subject input, marks input (0-100), and a live grade preview that updates as marks are entered.]*

#### Screenshot 6: Student Results View
*[Students see their personal information, summary cards (subjects, total marks, percentage, grade), a detailed results table, and a performance bar chart.]*

#### Screenshot 7: Search Results Page
*[The public search page accepts a roll number and displays the student's results with full summary — no login required.]*

---

## 8. TESTING

### 8.1 Testing Methodology

The system was tested using a combination of manual testing and functional testing across different user roles and scenarios.

### 8.2 Test Cases

| Test ID | Test Case | Input | Expected Output | Status |
|---------|-----------|-------|-----------------|--------|
| TC-01 | Admin login with valid credentials | admin / admin123 | Redirect to dashboard | PASS |
| TC-02 | Admin login with invalid credentials | admin / wrong | Error message displayed | PASS |
| TC-03 | Student login with roll number | 23BCA10820 / student123 | Redirect to results page | PASS |
| TC-04 | Add new student | Valid student details | Student added, success message | PASS |
| TC-05 | Add student with duplicate roll no | Existing roll number | Error: already exists | PASS |
| TC-06 | Add result with marks 85 | Student, subject, 85 | Grade auto-calculated as "A" | PASS |
| TC-07 | Add result with marks 35 | Student, subject, 35 | Grade auto-calculated as "F" | PASS |
| TC-08 | Edit student record | Modified name | Record updated successfully | PASS |
| TC-09 | Delete student | Confirm deletion | Student and results removed | PASS |
| TC-10 | Search by roll number | 23BCA10820 | Results displayed with summary | PASS |
| TC-11 | Search invalid roll number | XXXXX | "No student found" message | PASS |
| TC-12 | Download PDF result | Click PDF button | PDF downloaded with results | PASS |
| TC-13 | Dashboard analytics | Admin logged in | Charts rendered with data | PASS |
| TC-14 | Unauthorized access to admin page | Student session | Redirect with permission error | PASS |
| TC-15 | Responsive layout test | Mobile viewport | Layout adapts correctly | PASS |

### 8.3 Browser Compatibility

| Browser | Version | Status |
|---------|---------|--------|
| Google Chrome | 120+ | Compatible |
| Mozilla Firefox | 120+ | Compatible |
| Microsoft Edge | 120+ | Compatible |
| Safari | 17+ | Compatible |

---

## 9. RESULTS AND DISCUSSION

### 9.1 Results Achieved

The Student Result Management System has been successfully developed and tested. The key outcomes are:

1. **Functional Web Application:** A complete, working web application with all planned features implemented, including admin CRUD operations, student result viewing, PDF generation, and analytics.

2. **Role-Based Access Control:** The authentication system effectively separates admin and student functionality with secure session management.

3. **Automatic Computation:** The grade calculation system accurately computes grades, totals, percentages, and overall performance metrics.

4. **Data Visualization:** Interactive charts (doughnut chart for grade distribution, bar chart for subject averages) provide meaningful insights into student performance.

5. **PDF Reports:** Professional-quality PDF reports are generated on-demand with complete student information and result details.

### 9.2 Performance Analysis

- **Page Load Time:** Average page load time is under 500ms for all pages
- **Database Queries:** Optimized queries with proper indexing on roll_no and email fields
- **PDF Generation:** PDF reports are generated in under 1 second

### 9.3 Limitations

- The system uses SQLite, which may not be suitable for very large-scale deployments
- Password hashing uses SHA-256; bcrypt would provide better security for production
- No email notification system for result publication
- Single admin account (no admin management interface)

---

## 10. CONCLUSION

The **Student Result Management System** successfully meets all defined objectives and provides a comprehensive solution for managing student academic results in an educational institution. The system demonstrates the effective application of web development technologies and software engineering principles learned during the BCA program at Chandigarh University.

The project showcases proficiency in:
- Full-stack web development using Python Flask
- Database design and management with SQLite
- Frontend development with HTML, CSS, and JavaScript
- REST API design and implementation
- Authentication and authorization mechanisms
- Data visualization using Chart.js
- PDF document generation
- Responsive web design

The system is functional, user-friendly, and maintainable, making it suitable for small-to-medium educational institutions looking for a simple yet effective result management solution.

---

## 11. FUTURE ENHANCEMENTS

The following enhancements can be implemented in future versions:

1. **Email Notifications:** Automated email alerts to students when results are published.

2. **Semester/Year-wise Results:** Support for organizing results by academic terms.

3. **Bulk Upload:** CSV/Excel file import for bulk student and result data entry.

4. **Multi-Admin Support:** Multiple admin accounts with different permission levels.

5. **Student Registration:** Self-registration portal for students with admin approval workflow.

6. **Advanced Analytics:** Trend analysis, comparative performance charts, and predictive analytics.

7. **Database Migration:** Upgrade to PostgreSQL or MySQL for production deployment.

8. **Two-Factor Authentication:** Enhanced security with OTP-based login.

9. **Mobile Application:** Native mobile apps for Android and iOS.

10. **Audit Logging:** Track all changes made to records with timestamps and user information.

---

## 12. REFERENCES

1. Grinberg, M. (2018). *Flask Web Development: Developing Web Applications with Python*. O'Reilly Media.

2. Python Software Foundation. (2024). *Python 3 Documentation*. https://docs.python.org/3/

3. Pallets Projects. (2024). *Flask Documentation*. https://flask.palletsprojects.com/

4. SQLite Consortium. (2024). *SQLite Documentation*. https://www.sqlite.org/docs.html

5. Chart.js Contributors. (2024). *Chart.js Documentation*. https://www.chartjs.org/docs/

6. Mozilla Developer Network. (2024). *Web Development Documentation*. https://developer.mozilla.org/

7. OWASP Foundation. (2024). *OWASP Top Ten Web Application Security Risks*. https://owasp.org/www-project-top-ten/

8. Pressman, R. S. (2019). *Software Engineering: A Practitioner's Approach*. McGraw-Hill Education.

9. Sommerville, I. (2016). *Software Engineering*. Pearson Education.

10. Date, C. J. (2019). *An Introduction to Database Systems*. Pearson Education.

---

*This project report was prepared by NJABE NKWELLE (UID: 23BCA10820) as part of the BCA program at Chandigarh University, March 2026.*
