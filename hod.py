from tkinter import *
import os


root = Tk()
root.title("HOD Page")
root.geometry("500x450")


def view_student():

    root.destroy()

    os.system(
        "python view_student.py"
    )


def view_company():

    root.destroy()

    os.system(
        "python view_company_hod.py"
    )


def logout():

    root.destroy()

    os.system(
        "python login.py"
    )


Label(
    root,
    text="WELCOME HOD",
    font=("Arial", 22)
).pack(pady=70)


Button(
    root,
    text="VIEW STUDENT",
    width=20,
    command=view_student
).pack(pady=15)


Button(
    root,
    text="VIEW COMPANY",
    width=20,
    command=view_company
).pack(pady=15)


Button(
    root,
    text="LOGOUT",
    width=20,
    command=logout
).pack(pady=15)


root.mainloop()
