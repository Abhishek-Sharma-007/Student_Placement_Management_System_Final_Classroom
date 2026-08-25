from tkinter import *
import os


root = Tk()
root.title("Admin Page")
root.geometry("500x650")


def manage_user():

    root.destroy()

    os.system(
        "python listuser.py"
    )


def manage_student():

    root.destroy()

    os.system(
        "python manage_student.py"
    )


def search_student():

    root.destroy()

    os.system(
        "python search_student.py"
    )


def add_company():

    root.destroy()

    os.system(
        "python company.py"
    )


def logout():

    root.destroy()

    os.system(
        "python login.py"
    )


Label(
    root,
    text="WELCOME ADMIN",
    font=("Arial", 22)
).pack(pady=60)


Button(
    root,
    text="MANAGE USER",
    width=20,
    command=manage_user
).pack(pady=10)


Button(
    root,
    text="MANAGE STUDENT",
    width=20,
    command=manage_student
).pack(pady=10)


Button(
    root,
    text="SEARCH STUDENT",
    width=20,
    command=search_student
).pack(pady=10)


Button(
    root,
    text="ADD COMPANY",
    width=20,
    command=add_company
).pack(pady=10)


Button(
    root,
    text="LOGOUT",
    width=20,
    command=logout
).pack(pady=20)


root.mainloop()
