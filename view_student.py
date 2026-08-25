import tkinter as tk
from tkinter import ttk
import pymysql
import os


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="py89"
)

cursor = conn.cursor()


cursor.execute(
    "SELECT rollno FROM student"
)

rollnos = cursor.fetchall()


root = tk.Tk()
root.title("View Student")
root.geometry("700x700")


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


def showdata(event):

    rollno = mycombo.get()

    cursor.execute(
        "SELECT * FROM student WHERE rollno=%s",
        (rollno,)
    )

    student = cursor.fetchone()

    if student:

        id_var.set(student[0])
        name_var.set(student[1])

        # student[3] is password,
        # so remaining details start from index 4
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
        "python hod.py"
    )


tk.Label(
    root,
    text="VIEW STUDENT",
    font=("Arial", 22)
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=30
)


tk.Label(
    root,
    text="Select Roll No"
).grid(
    row=1,
    column=0,
    padx=10,
    pady=10
)


mycombo = ttk.Combobox(
    root,
    textvariable=rollno_var,
    width=30
)

mycombo.grid(
    row=1,
    column=1,
    padx=10,
    pady=10
)


mycombo["values"] = rollnos


mycombo.bind(
    "<<ComboboxSelected>>",
    showdata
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
        pady=7,
        sticky="w"
    )

    tk.Label(
        root,
        textvariable=item[1]
    ).grid(
        row=i,
        column=1,
        padx=10,
        pady=7,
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
