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
root.title("Add Company")
root.geometry("600x600")


cname_var = tk.StringVar()
email_var = tk.StringVar()
turnover_var = tk.StringVar()
employee_var = tk.StringVar()
address_var = tk.StringVar()
area_var = tk.StringVar()


def add_company():

    cname = cname_var.get()
    email = email_var.get()
    turnover = turnover_var.get()
    no_employee = employee_var.get()
    address = address_var.get()
    area = area_var.get()

    if cname:

        cursor.execute(
            """
            INSERT INTO company
            (cname,email,turnover,no_employee,address,area)
            VALUES(%s,%s,%s,%s,%s,%s)
            """,
            (
                cname,
                email,
                turnover,
                no_employee,
                address,
                area
            )
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Company Added Successfully"
        )


def back():

    root.destroy()

    os.system(
        "python admin.py"
    )


tk.Label(
    root,
    text="ADD COMPANY",
    font=("Arial", 22)
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=30
)


fields = [
    ("Company Name", cname_var),
    ("Email", email_var),
    ("Turnover", turnover_var),
    ("No. of Employees", employee_var),
    ("Address", address_var),
    ("Area", area_var),
]


for i, item in enumerate(fields, start=1):

    tk.Label(
        root,
        text=item[0]
    ).grid(
        row=i,
        column=0,
        padx=10,
        pady=10
    )

    tk.Entry(
        root,
        textvariable=item[1],
        width=35
    ).grid(
        row=i,
        column=1,
        padx=10,
        pady=10
    )


tk.Button(
    root,
    text="ADD COMPANY",
    width=18,
    command=add_company
).grid(
    row=7,
    column=0,
    columnspan=2,
    pady=20
)


tk.Button(
    root,
    text="Back",
    width=18,
    command=back
).grid(
    row=8,
    column=0,
    columnspan=2,
    pady=10
)


root.mainloop()
