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
root.title("Search Student")
root.geometry("700x650")


rollno_var = tk.StringVar()

id_var = tk.StringVar()
name_var = tk.StringVar()
father_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
year_pass_var = tk.StringVar()
college_var = tk.StringVar()
university_var = tk.StringVar()
marks_var = tk.StringVar()
percentage_var = tk.StringVar()


def search_student():

    rollno = rollno_var.get()

    cursor.execute(
        "SELECT * FROM student WHERE rollno=%s",
        (rollno,)
    )

    student = cursor.fetchone()

    if student:

        id_var.set(student[0])
        name_var.set(student[1])

        # student[3] is password,
        # so details continue from index 4
        father_var.set(student[4])
        phone_var.set(student[5])
        email_var.set(student[6])
        year_pass_var.set(student[7])
        college_var.set(student[8])
        university_var.set(student[9])
        marks_var.set(student[10])
        percentage_var.set(student[11])

    else:

        messagebox.showwarning(
            "Not Found",
            "Student Roll Number Not Found"
        )


def back():

    root.destroy()

    os.system(
        "python admin.py"
    )


tk.Label(
    root,
    text="SEARCH STUDENT",
    font=("Arial", 22)
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=30
)


tk.Label(root, text="Enter Roll No").grid(row=1, column=0, padx=10, pady=10)
tk.Entry(root, textvariable=rollno_var, width=30).grid(row=1, column=1, padx=10, pady=10)


tk.Button(
    root,
    text="Search",
    width=15,
    command=search_student
).grid(
    row=2,
    column=0,
    columnspan=2,
    pady=15
)


details = [
    ("Student ID", id_var),
    ("Name", name_var),
    ("Roll No", rollno_var),
    ("Father Name", father_var),
    ("Phone", phone_var),
    ("Email", email_var),
    ("Year Pass", year_pass_var),
    ("College", college_var),
    ("University", university_var),
    ("Marks", marks_var),
    ("Percentage", percentage_var),
]


for i, item in enumerate(details, start=3):

    tk.Label(
        root,
        text=item[0]
    ).grid(
        row=i,
        column=0,
        padx=10,
        pady=5,
        sticky="w"
    )

    tk.Label(
        root,
        textvariable=item[1]
    ).grid(
        row=i,
        column=1,
        padx=10,
        pady=5,
        sticky="w"
    )


tk.Button(
    root,
    text="Back",
    command=back
).grid(
    row=15,
    column=0,
    columnspan=2,
    pady=20
)


root.mainloop()
