import tkinter as tk
import pymysql
from tkinter import messagebox
import os


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="py89"
)

cursor = conn.cursor()


def Signup():

    username = name.get()
    psw = password.get()
    address1 = address.get()
    city1 = city.get()
    phone1 = phone.get()

    cursor.execute(
        "INSERT INTO login(name,password,address,city,phone) VALUES(%s,%s,%s,%s,%s)",
        (username, psw, address1, city1, phone1)
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Data Inserted Successfully"
    )


def home():

    root.destroy()

    os.system(
        "python home.py"
    )


root = tk.Tk()
root.title("Signup Page")
root.geometry("500x600")


tk.Label(
    root,
    text="SIGNUP",
    font=("Arial", 20)
).pack(pady=20)


tk.Label(root, text="Name").pack(pady=5)
name = tk.Entry(root)
name.pack(pady=5)


tk.Label(root, text="Password").pack(pady=5)
password = tk.Entry(root)
password.pack(pady=5)


tk.Label(root, text="Address").pack(pady=5)
address = tk.Entry(root)
address.pack(pady=5)


tk.Label(root, text="City").pack(pady=5)
city = tk.Entry(root)
city.pack(pady=5)


tk.Label(root, text="Phone").pack(pady=5)
phone = tk.Entry(root)
phone.pack(pady=5)


tk.Button(
    root,
    text="Signup",
    command=Signup
).pack(pady=20)


tk.Button(
    root,
    text="Back",
    command=home
).pack(pady=5)


root.mainloop()
