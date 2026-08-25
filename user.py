from tkinter import *


root = Tk()

root.title("Old User Page")

root.geometry("500x350")


Label(
    root,
    text="This old user.py is kept only for the previous assignment.",
    wraplength=400,
    font=("Arial", 14)
).pack(pady=100)


root.mainloop()
