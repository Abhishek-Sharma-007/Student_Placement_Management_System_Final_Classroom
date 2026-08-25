from tkinter import *
from tkinter import messagebox
import os
import sys


# login.py sends the student's Roll No
# as a command-line value.
rollno = ""

if len(sys.argv) > 1:
    rollno = sys.argv[1]


root = Tk()
root.title("Student Page")
root.geometry("500x550")


def post_resume():

    messagebox.showinfo(
        "Post Resume",
        "Resume upload logic has not yet been taught by Sir."
    )


def view_company():

    root.destroy()

    os.system(
        'python view_company_student.py "' + str(rollno) + '"'
    )


def test():

    root.destroy()

    os.system(
        'python test.py "' + str(rollno) + '"'
    )


def logout():

    root.destroy()

    os.system(
        "python login.py"
    )


Label(
    root,
    text="WELCOME STUDENT",
    font=("Arial", 22)
).pack(pady=50)


Label(
    root,
    text="Roll No: " + str(rollno),
    font=("Arial", 12)
).pack(pady=5)


Button(
    root,
    text="POST RESUME",
    width=20,
    command=post_resume
).pack(pady=12)


Button(
    root,
    text="VIEW COMPANY",
    width=20,
    command=view_company
).pack(pady=12)


Button(
    root,
    text="TEST",
    width=20,
    command=test
).pack(pady=12)


Button(
    root,
    text="LOGOUT",
    width=20,
    command=logout
).pack(pady=12)


root.mainloop()
