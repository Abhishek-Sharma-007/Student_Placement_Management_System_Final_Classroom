import tkinter as tk
from tkinter import messagebox
import pymysql
import os


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="py89"
)

cursor = conn.cursor()


root = tk.Tk()
root.title("Manage Student")
root.geometry("1100x760")


name_var = tk.StringVar()
rollno_var = tk.StringVar()
password_var = tk.StringVar()
father_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
year_pass_var = tk.StringVar()
college_var = tk.StringVar()
university_var = tk.StringVar()
marks_var = tk.StringVar()
percentage_var = tk.StringVar()


fields = [
    ("Student Name", name_var),
    ("Roll No", rollno_var),
    ("Password", password_var),
    ("Father Name", father_var),
    ("Phone", phone_var),
    ("Email", email_var),
    ("Year Pass", year_pass_var),
    ("College", college_var),
    ("University", university_var),
    ("Marks", marks_var),
    ("Percentage", percentage_var),
]


for row_no, item in enumerate(fields):

    label_text = item[0]
    variable = item[1]

    tk.Label(
        root,
        text=label_text
    ).grid(
        row=row_no,
        column=0,
        padx=10,
        pady=5
    )

    tk.Entry(
        root,
        textvariable=variable,
        width=30
    ).grid(
        row=row_no,
        column=1,
        padx=10,
        pady=5
    )


student_listbox = tk.Listbox(
    root,
    width=150,
    height=15
)

student_listbox.grid(
    row=15,
    column=0,
    columnspan=6,
    padx=10,
    pady=20
)


student_list = []


def view_student():

    student_listbox.delete(
        0,
        tk.END
    )

    cursor.execute(
        "SELECT * FROM student"
    )

    global student_list

    student_list = cursor.fetchall()

    for student in student_list:

        student_listbox.insert(
            tk.END,
            student
        )


def add_student():

    name = name_var.get()
    rollno = rollno_var.get()
    password = password_var.get()
    father = father_var.get()
    phone = phone_var.get()
    email = email_var.get()
    year_pass = year_pass_var.get()
    college = college_var.get()
    university = university_var.get()
    marks = marks_var.get()
    percentage = percentage_var.get()

    if name and rollno and password:

        cursor.execute(
            """
            INSERT INTO student
            (
                name,
                rollno,
                password,
                father,
                phone,
                email,
                year_pass,
                college,
                university,
                marks,
                percentage
            )
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                name,
                rollno,
                password,
                father,
                phone,
                email,
                year_pass,
                college,
                university,
                marks,
                percentage
            )
        )

        conn.commit()

        view_student()

    else:

        messagebox.showwarning(
            "Input Error",
            "Please enter Name, Roll No and Password"
        )


def delete_student():

    selected = student_listbox.curselection()

    if selected:

        index = selected[0]

        student = student_list[index]

        student_id = student[0]

        cursor.execute(
            "DELETE FROM student WHERE id=%s",
            (student_id,)
        )

        conn.commit()

        view_student()


def update_student():

    selected = student_listbox.curselection()

    if selected:

        index = selected[0]

        student = student_list[index]

        student_id = student[0]

        cursor.execute(
            """
            UPDATE student
            SET
                name=%s,
                rollno=%s,
                password=%s,
                father=%s,
                phone=%s,
                email=%s,
                year_pass=%s,
                college=%s,
                university=%s,
                marks=%s,
                percentage=%s
            WHERE id=%s
            """,
            (
                name_var.get(),
                rollno_var.get(),
                password_var.get(),
                father_var.get(),
                phone_var.get(),
                email_var.get(),
                year_pass_var.get(),
                college_var.get(),
                university_var.get(),
                marks_var.get(),
                percentage_var.get(),
                student_id
            )
        )

        conn.commit()

        view_student()


def on_select(event):

    selected = student_listbox.curselection()

    if selected:

        index = selected[0]

        student = student_list[index]

        # student tuple after password column:
        # 0 id
        # 1 name
        # 2 rollno
        # 3 password
        # 4 father
        # 5 phone
        # 6 email
        # 7 year_pass
        # 8 college
        # 9 university
        # 10 marks
        # 11 percentage

        name_var.set(student[1])
        rollno_var.set(student[2])
        password_var.set(student[3])
        father_var.set(student[4])
        phone_var.set(student[5])
        email_var.set(student[6])
        year_pass_var.set(student[7])
        college_var.set(student[8])
        university_var.set(student[9])
        marks_var.set(student[10])
        percentage_var.set(student[11])


def back():

    root.destroy()

    os.system(
        "python admin.py"
    )


tk.Button(root, text="Add", width=12, command=add_student).grid(row=11, column=0, padx=10, pady=10)
tk.Button(root, text="Update", width=12, command=update_student).grid(row=11, column=1, padx=10, pady=10)
tk.Button(root, text="Delete", width=12, command=delete_student).grid(row=12, column=0, padx=10, pady=10)
tk.Button(root, text="View", width=12, command=view_student).grid(row=12, column=1, padx=10, pady=10)
tk.Button(root, text="Back", width=12, command=back).grid(row=13, column=0, columnspan=2, pady=10)


student_listbox.bind(
    "<<ListboxSelect>>",
    on_select
)


view_student()


root.mainloop()
