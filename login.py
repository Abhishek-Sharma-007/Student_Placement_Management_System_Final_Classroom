import tkinter as tk
import pymysql
import os


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="py89"
)

cursor = conn.cursor()


def Login():

    username = name.get()
    psw = password.get()

    # -----------------------------------------
    # ADMIN LOGIN
    # -----------------------------------------
    if username == "admin" and psw == "admin":

        cursor.execute(
            "SELECT * FROM login WHERE name=%s AND password=%s",
            (username, psw)
        )

        row = cursor.fetchone()

        if row:

            root.destroy()

            os.system(
                "python admin.py"
            )

        else:

            root.destroy()

            os.system(
                "python invalid.py"
            )

    # -----------------------------------------
    # HOD LOGIN
    # -----------------------------------------
    elif username == "hod" and psw == "hod":

        cursor.execute(
            "SELECT * FROM login WHERE name=%s AND password=%s",
            (username, psw)
        )

        row = cursor.fetchone()

        if row:

            root.destroy()

            os.system(
                "python hod.py"
            )

        else:

            root.destroy()

            os.system(
                "python invalid.py"
            )

    # -----------------------------------------
    # STUDENT LOGIN
    # Student enters:
    # username = Roll No
    # password = Student Password
    # -----------------------------------------
    else:

        cursor.execute(
            "SELECT * FROM student WHERE rollno=%s AND password=%s",
            (username, psw)
        )

        student = cursor.fetchone()

        if student:

            rollno = student[2]

            root.destroy()

            # Pass logged-in student's roll number
            # to student.py
            os.system(
                'python student.py "' + str(rollno) + '"'
            )

        else:

            root.destroy()

            os.system(
                "python invalid.py"
            )


root = tk.Tk()
root.title("Login Page")
root.geometry("500x430")


tk.Label(
    root,
    text="LOGIN",
    font=("Arial", 20)
).pack(pady=30)


tk.Label(
    root,
    text="Admin/HOD: Enter Name\nStudent: Enter Roll No"
).pack(pady=5)


name = tk.Entry(root)
name.pack(pady=5)


tk.Label(
    root,
    text="Password"
).pack(pady=5)


password = tk.Entry(root)
password.pack(pady=5)


tk.Button(
    root,
    text="Login",
    command=Login
).pack(pady=20)


def home():

    root.destroy()

    os.system(
        "python home.py"
    )


tk.Button(
    root,
    text="Back",
    command=home
).pack(pady=5)


root.mainloop()
