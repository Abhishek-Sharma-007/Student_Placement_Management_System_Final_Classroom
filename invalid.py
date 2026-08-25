from tkinter import *
import os


root = Tk()
root.title("Invalid Login")
root.geometry("500x350")


def login():

    root.destroy()

    os.system(
        "python login.py"
    )


Label(
    root,
    text="INVALID USERNAME OR PASSWORD",
    font=("Arial", 18)
).pack(pady=80)


Button(
    root,
    text="Try Again",
    command=login
).pack(pady=10)


root.mainloop()
