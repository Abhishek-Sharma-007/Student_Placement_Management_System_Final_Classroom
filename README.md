# Student Placement Management System

A beginner-friendly desktop application developed as a classroom project under the guidance of **Umesh Sir**.

The project demonstrates how a Tkinter graphical interface communicates with a MySQL/MariaDB database through Python and PyMySQL. It was developed gradually through four classroom assignments. Each assignment adds new features while preserving the work completed in the previous assignment.

The code deliberately uses straightforward Python functions, Tkinter widgets, SQL queries, and file-to-file navigation so that the complete program can be understood and explained in class or during a viva.

## Technologies Used

- Python
- Tkinter
- PyMySQL
- MySQL/MariaDB through XAMPP
- VS Code
- Windows
- Project-level virtual environment

## Main Learning Objective

The central data flow used throughout the project is:

```text
Tkinter Entry or selection
        ↓
      .get()
        ↓
Python variable
        ↓
cursor.execute(SQL)
        ↓
MySQL/MariaDB
        ↓
INSERT / SELECT / UPDATE / DELETE
        ↓
commit() / fetchone() / fetchall()
        ↓
Python tuple or list
        ↓
Tkinter Label / StringVar / Listbox / Combobox
```

The project also demonstrates CRUD operations:

```text
C = Create = Add    = INSERT
R = Read   = View   = SELECT
U = Update = Edit   = UPDATE
D = Delete          = DELETE
```

---

## Assignment 1: Basic Login System and Manage User

### Assignment question

Create a basic Tkinter application connected to MySQL. The application should provide Home, Signup, and Login pages. It should check the entered username and password against the database, open the correct page after a successful login, and show an invalid-login page when the credentials are incorrect.

The Admin page should also provide a **Manage User** feature where records from the `login` table can be added, viewed, updated, and deleted.

### What we implemented

- Created a Home page with **LOGIN** and **SIGNUP** buttons.
- Created a Signup form containing Name, Password, Address, City, and Phone fields.
- Used `.get()` to collect values from the Tkinter Entry widgets.
- Inserted new users into the `login` table using a parameterized `INSERT` query.
- Used `conn.commit()` to save inserted, updated, and deleted records.
- Created a Login page that checks credentials using `SELECT` and `fetchone()`.
- Opened the Admin page for valid Admin credentials.
- Displayed a separate Invalid Login page for incorrect credentials.
- Created Manage User CRUD operations:
  - **Add** uses `INSERT`.
  - **View** uses `SELECT` and `fetchall()`.
  - **Update** uses `UPDATE` with the selected database ID.
  - **Delete** uses `DELETE` with the selected database ID.
- Displayed database rows in a Tkinter Listbox.
- Used `curselection()` to find the selected Listbox row.
- Used `StringVar.set()` to place the selected user's details into the input fields.

### Assignment 1 flow

```text
home.py
   ├── LOGIN  → login.py
   └── SIGNUP → signup.py

login.py
   ├── valid Admin → admin.py
   └── invalid     → invalid.py

admin.py
   └── MANAGE USER → listuser.py
```

### Files created or updated for Assignment 1

- `home.py` — main Home page and initial navigation.
- `signup.py` — registration form and `INSERT` operation.
- `login.py` — username and password verification.
- `admin.py` — original Admin dashboard.
- `user.py` — original User page retained from the earlier assignment.
- `invalid.py` — invalid-credentials message and Try Again navigation.
- `listuser.py` — complete Manage User CRUD interface.

### Database table used

```text
login
├── id
├── name
├── password
├── address
├── city
└── phone
```

---

## Assignment 2: Manage Student and Search Student

### Assignment question

Extend the existing Admin section without removing the previous Manage User functionality. Add a **Manage Student** page where the Admin can perform CRUD operations on student records. Also add a **Search Student** page where the Admin can enter a roll number and view the complete details of the matching student.

The student information includes Name, Roll Number, Father Name, Phone, Email, Passing Year, College, University, Marks, and Percentage. A Password field is also present in the current student structure so that an actual student can log in during the later assignment.

### What we implemented

- Added **MANAGE STUDENT** and **SEARCH STUDENT** buttons to the Admin dashboard.
- Created a Student form using Tkinter Entry widgets and StringVar variables.
- Implemented Student CRUD operations using the `student` table.
- Displayed all Student rows in a Listbox using `fetchall()`.
- Connected `<<ListboxSelect>>` to a function that fills the form with the selected Student's values.
- Used the Student database ID for Update and Delete operations.
- Added a Search Student form that accepts a Roll Number.
- Used a parameterized query with `WHERE rollno=%s`.
- Used `fetchone()` because only one matching Student record is required.
- Displayed the complete Student details using Tkinter StringVar values and Labels.
- Added Back buttons so both pages can return to the Admin dashboard.

### Assignment 2 flow

```text
admin.py
   ├── MANAGE STUDENT
   │         ↓
   │   manage_student.py
   │         ↓
   │   Add / View / Update / Delete
   │         ↓
   │      student table
   │
   └── SEARCH STUDENT
             ↓
      search_student.py
             ↓
      Enter Roll Number
             ↓
      SELECT ... WHERE rollno=%s
             ↓
      Display full details
```

### Files created or updated for Assignment 2

- `admin.py` — added Manage Student and Search Student navigation.
- `manage_student.py` — Student CRUD form and Listbox selection logic.
- `search_student.py` — Student search by Roll Number.

### Current Student tuple indexes

After adding the Password column, a fetched Student row follows this order:

```text
student[0]  = id
student[1]  = name
student[2]  = rollno
student[3]  = password
student[4]  = father
student[5]  = phone
student[6]  = email
student[7]  = year_pass
student[8]  = college
student[9]  = university
student[10] = marks
student[11] = percentage
```

---

## Assignment 3: Admin, HOD, Student, and Company Features

### Assignment question

Expand the placement system so that it supports three main roles: **Admin**, **HOD**, and **Student**.

The Admin should be able to add company information. The HOD should be able to select a Student Roll Number from a Combobox, view the corresponding Student's full details, and view Company records. A Student should log in using an actual Roll Number and Password and should receive a dashboard containing Post Resume, View Company, Test, and Logout options.

### What we implemented

- Added the HOD login route using the classroom credentials `hod/hod`.
- Created a simple HOD dashboard with View Student, View Company, and Logout buttons.
- Loaded Student Roll Numbers from MySQL into a `ttk.Combobox`.
- Used `<<ComboboxSelected>>` to detect the selected Roll Number.
- Fetched and displayed the selected Student's complete details.
- Added an **ADD COMPANY** option to the Admin dashboard.
- Created a Company form containing Company Name, Email, Turnover, Number of Employees, Address, and Area.
- Inserted Company information into the `company` table.
- Displayed Company records for both HOD and Student users.
- Connected Student authentication to the `student` table instead of using the old generic `user/user` login.
- Used the Student Roll Number as the username and `student.password` as the password.
- Passed the authenticated Student Roll Number between Python files using `sys.argv`.
- Kept Post Resume as an informative placeholder because resume upload and storage have not yet been taught.
- Added Back and Logout navigation using the simple `os.system()` classroom approach.

### Role and login flow

```text
                         login.py
                            |
          ┌─────────────────┼─────────────────┐
          |                 |                 |
     admin/admin         hod/hod       Roll No/Password
          |                 |                 |
          ↓                 ↓                 ↓
       admin.py           hod.py          student.py
```

### HOD Student Combobox flow

```text
SELECT rollno FROM student
            ↓
         fetchall()
            ↓
     Combobox values
            ↓
HOD selects a Roll Number
            ↓
  <<ComboboxSelected>>
            ↓
SELECT * FROM student WHERE rollno=%s
            ↓
         fetchone()
            ↓
Display full Student details
```

### Passing the Student identity

```text
login.py
   ↓
valid Student record found
   ↓
read student[2] as Roll Number
   ↓
pass Roll Number to student.py
   ↓
student.py passes it to other Student pages
```

This allows the application to know which actual Student is logged in.

### Files created or updated for Assignment 3

- `login.py` — added HOD authentication and Student Roll Number/Password authentication.
- `admin.py` — added Add Company navigation.
- `manage_student.py` — included the Student Password field used for authentication.
- `hod.py` — HOD dashboard.
- `view_student.py` — Student Roll Number Combobox and full-detail display.
- `company.py` — Add Company form and database insertion.
- `view_company_hod.py` — Company records for HOD.
- `student.py` — Student dashboard and authenticated Roll Number handling.
- `view_company_student.py` — Company records for Student users.
- `user.py` — retained as a record of the earlier assignment.

### Company table expected by the current code

```text
company
├── id
├── cname
├── email
├── turnover
├── no_employee
├── address
└── area
```

---

## Assignment 4: Online Test Module

### Assignment question

Add an Online Test feature to the Student dashboard. The Student should select one subject from **Reasoning**, **Aptitude**, **English**, or **GK**. The program should retrieve questions for the selected subject from MySQL, show one question with four possible answers, allow the Student to select an answer using a Radiobutton, move to the next question, calculate the score, and display the final result.

Each question record contains:

```text
qno
question
option1
option2
option3
option4
answer
```

Sir's classroom note mentions 10 questions but does not clearly establish whether that means 10 questions in total or 10 questions per subject. The current implementation therefore reads up to 10 available questions from the selected subject table.

### What we implemented

- Added a **TEST** button to the Student dashboard.
- Passed the authenticated Student Roll Number from `student.py` to `test.py`.
- Created a subject Combobox containing Reasoning, Aptitude, English, and GK.
- Mapped each controlled Combobox choice to its corresponding database table.
- Used `SELECT * FROM selected_table ORDER BY qno LIMIT 10` to retrieve questions.
- Stored the rows returned by `fetchall()` in a Python `questions` list.
- Displayed one question and four possible answers at a time.
- Used one StringVar with four Radiobutton widgets to store the selected answer.
- Used **NEXT** to compare the selected value with the correct database answer.
- Increased the score by one whenever the selected answer matched the stored answer.
- Continued until all available questions were completed.
- Displayed the Student Roll Number and final score in a Tkinter message box.
- Added a Back button that returns to the same authenticated Student dashboard.

### Assignment 4 flow

```text
student.py
    ↓
   TEST
    ↓
test.py receives Roll Number
    ↓
Student selects a subject
    ↓
Reasoning / Aptitude / English / GK
    ↓
SELECT questions ORDER BY qno LIMIT 10
    ↓
fetchall()
    ↓
display one question and four Radiobuttons
    ↓
Student selects an answer
    ↓
NEXT compares it with question[6]
    ↓
score increases when correct
    ↓
display final score
```

### Question tuple indexes

```text
question[0] = qno
question[1] = question text
question[2] = option1
question[3] = option2
question[4] = option3
question[5] = option4
question[6] = correct answer
```

### Files created or updated for Assignment 4

- `student.py` — Test button and Roll Number forwarding.
- `test.py` — subject selection, question display, answer checking, navigation, and scoring.
- `database_setup_reference.sql` — reference schemas for the four question tables and clearly labelled sample questions.

### Current Test limitations

- The reference SQL contains only sample questions; Sir's actual question bank must be entered manually.
- The score is displayed but is not stored in MySQL because a Result table has not been assigned.
- No additional result, attempt, or answer-history tables have been invented.

---

## Current Application Structure

```text
HOME
  ↓
LOGIN
  ├── ADMIN
  │     ├── Manage User
  │     ├── Manage Student
  │     ├── Search Student
  │     └── Add Company
  │
  ├── HOD
  │     ├── View Student through Roll Number Combobox
  │     └── View Company
  │
  └── STUDENT
        ├── Post Resume placeholder
        ├── View Company
        └── Online Test
              ├── Reasoning
              ├── Aptitude
              ├── English
              └── GK
```

## Current Database Structure

The application expects the `py89` database to contain approximately these tables:

```text
py89
├── login
├── student
├── company
├── reasoning
├── aptitude
├── english
└── gk
```

## Back Navigation

Back navigation is available on the major child pages:

- Manage User → Admin
- Manage Student → Admin
- Search Student → Admin
- Add Company → Admin
- HOD View Student → HOD
- HOD View Company → HOD
- Student View Company → Student
- Online Test → Student

The project uses the classroom navigation pattern:

```python
root.destroy()
os.system("python admin.py")
```

## Setup Instructions

### 1. Prerequisites

Install Python, XAMPP, and VS Code.

Apache is not required for this desktop Tkinter application. Only the XAMPP MySQL/MariaDB service must be running.

### 2. Create or activate the virtual environment

The current project folder uses `venv`.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install the dependency

```powershell
python -m pip install -r requirements.txt
```

The external dependency used by this project is PyMySQL.

### 4. Start and inspect MySQL

Open the XAMPP Control Panel and start **MySQL**. The application expects:

```text
Server:   localhost:3306
User:     root
Password: empty
Database: py89
```

Open the MySQL/MariaDB terminal:

```powershell
& "C:\xampp\mysql\bin\mysql.exe" -u root
```

Inspect the current database before changing it:

```sql
USE py89;
SHOW TABLES;

DESCRIBE login;
DESCRIBE student;
DESCRIBE company;
DESCRIBE reasoning;
DESCRIBE aptitude;
DESCRIBE english;
DESCRIBE gk;
```

Use `database_setup_reference.sql` only as a classroom reference. Do not recreate or alter tables that already exist.

### 5. Run the application

```powershell
python home.py
```

## Login Information

### Admin

```text
Username: admin
Password: admin
```

The same record must exist in the `login` table.

### HOD

```text
Username: hod
Password: hod
```

The same record must exist in the `login` table.

### Student

```text
Username: Student Roll Number
Password: Password stored in the student table
```

## Important Classroom Notes

- Start XAMPP MySQL before opening a page that connects to the database.
- `home.py` can open without MySQL because it creates only a Tkinter window.
- Database pages connect to `py89` when their Python files start.
- Questions should normally be inserted manually through SQL so the database process can be learned.
- `database_setup_reference.sql` is a reference, not an instruction to recreate everything.
- The old `user.py` file is retained to preserve the history of Assignment 1.
- Post Resume is currently a placeholder.
- Test results are not yet saved in the database.
- The implementation intentionally remains at a beginner-friendly classroom level.

## Project Status

All four classroom assignment stages are represented in the source code. Runtime operation depends on XAMPP MySQL being active and the live `py89` database containing schemas and records that match the Python code.

## Acknowledgement

This project was developed as part of classroom learning under the guidance of **Umesh Sir** to understand Python, Tkinter, PyMySQL, SQL CRUD operations, event-driven programming, and database-connected desktop applications.
