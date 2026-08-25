from tkinter import *
import os

root = Tk()
root.title("Home Page")
root.geometry("500x400")


def login():
    root.destroy()
    os.system("python login.py")


def signup():
    root.destroy()
    os.system("python signup.py")


Label(
    root,
    text="STUDENT PLACEMENT MANAGEMENT SYSTEM",
    font=("Arial", 18)
).pack(pady=50)


Button(
    root,
    text="LOGIN",
    width=15,
    command=login
).pack(pady=10)


Button(
    root,
    text="SIGNUP",
    width=15,
    command=signup
).pack(pady=10)


root.mainloop()
