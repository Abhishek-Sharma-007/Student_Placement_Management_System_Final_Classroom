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
root.title("Manage Users")
root.geometry("750x650")


name_var = tk.StringVar()
password_var = tk.StringVar()
address_var = tk.StringVar()
city_var = tk.StringVar()
phone_var = tk.StringVar()


tk.Label(root, text="Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=name_var).grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Password").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=password_var).grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Address").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=address_var).grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="City").grid(row=3, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=city_var).grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Phone").grid(row=4, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=phone_var).grid(row=4, column=1, padx=10, pady=5)


user_listbox = tk.Listbox(
    root,
    width=90,
    height=18
)

user_listbox.grid(
    row=9,
    column=0,
    columnspan=5,
    padx=10,
    pady=20
)


user_list = []


def view_user():

    user_listbox.delete(
        0,
        tk.END
    )

    cursor.execute(
        "SELECT * FROM login"
    )

    global user_list

    user_list = cursor.fetchall()

    for user in user_list:

        user_listbox.insert(
            tk.END,
            user
        )


def add_user():

    name = name_var.get()
    password = password_var.get()
    address = address_var.get()
    city = city_var.get()
    phone = phone_var.get()

    if name and password:

        cursor.execute(
            """
            INSERT INTO login
            (name,password,address,city,phone)
            VALUES(%s,%s,%s,%s,%s)
            """,
            (
                name,
                password,
                address,
                city,
                phone
            )
        )

        conn.commit()

        view_user()

    else:

        messagebox.showwarning(
            "Input Error",
            "Please enter Name and Password"
        )


def delete_user():

    selected = user_listbox.curselection()

    if selected:

        index = selected[0]
        user = user_list[index]
        user_id = user[0]

        cursor.execute(
            "DELETE FROM login WHERE id=%s",
            (user_id,)
        )

        conn.commit()

        view_user()


def update_user():

    selected = user_listbox.curselection()

    if selected:

        index = selected[0]
        user = user_list[index]
        user_id = user[0]

        name = name_var.get()
        password = password_var.get()
        address = address_var.get()
        city = city_var.get()
        phone = phone_var.get()

        cursor.execute(
            """
            UPDATE login
            SET name=%s,
                password=%s,
                address=%s,
                city=%s,
                phone=%s
            WHERE id=%s
            """,
            (
                name,
                password,
                address,
                city,
                phone,
                user_id
            )
        )

        conn.commit()

        view_user()


def on_select(event):

    selected = user_listbox.curselection()

    if selected:

        index = selected[0]
        user = user_list[index]

        name_var.set(user[1])
        password_var.set(user[2])
        address_var.set(user[3])
        city_var.set(user[4])
        phone_var.set(user[5])


def back():

    root.destroy()

    os.system(
        "python admin.py"
    )


tk.Button(root, text="Add", command=add_user).grid(row=5, column=0, padx=10, pady=10)
tk.Button(root, text="Update", command=update_user).grid(row=5, column=1, padx=10, pady=10)
tk.Button(root, text="Delete", command=delete_user).grid(row=6, column=0, padx=10, pady=10)
tk.Button(root, text="View", command=view_user).grid(row=6, column=1, padx=10, pady=10)
tk.Button(root, text="Back", command=back).grid(row=7, column=0, columnspan=2, pady=10)


user_listbox.bind(
    "<<ListboxSelect>>",
    on_select
)


view_user()


root.mainloop()
