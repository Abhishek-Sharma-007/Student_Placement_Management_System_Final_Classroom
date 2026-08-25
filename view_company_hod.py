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


root = tk.Tk()
root.title("View Company")
root.geometry("1100x600")


tk.Label(
    root,
    text="COMPANY DETAILS",
    font=("Arial", 22)
).pack(pady=25)


company_listbox = tk.Listbox(
    root,
    width=150,
    height=22
)

company_listbox.pack(
    padx=20,
    pady=20
)


def view_company():

    company_listbox.delete(
        0,
        tk.END
    )

    cursor.execute(
        "SELECT * FROM company"
    )

    companies = cursor.fetchall()

    for company in companies:

        company_listbox.insert(
            tk.END,
            company
        )


def back():

    root.destroy()

    os.system(
        "python hod.py"
    )


tk.Button(
    root,
    text="Back",
    command=back
).pack(pady=10)


view_company()


root.mainloop()
