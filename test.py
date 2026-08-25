import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import pymysql
import os
import sys


rollno = ""

if len(sys.argv) > 1:
    rollno = sys.argv[1]


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="py89"
)

cursor = conn.cursor()


root = tk.Tk()
root.title("Student Test")
root.geometry("850x650")


subject_var = tk.StringVar()
answer_var = tk.StringVar()


questions = []
current_question = 0
score = 0


# ------------------------------------------------
# Load questions according to selected subject
# ------------------------------------------------
def start_test():

    global questions
    global current_question
    global score

    subject = subject_var.get()

    if subject == "Reasoning":
        table = "reasoning"

    elif subject == "Aptitude":
        table = "aptitude"

    elif subject == "English":
        table = "english"

    elif subject == "GK":
        table = "gk"

    else:

        messagebox.showwarning(
            "Select Subject",
            "Please select a subject"
        )

        return

    cursor.execute(
        "SELECT * FROM " + table + " ORDER BY qno LIMIT 10"
    )

    questions = cursor.fetchall()

    if len(questions) == 0:

        messagebox.showwarning(
            "No Questions",
            "No questions found in this subject table"
        )

        return

    current_question = 0
    score = 0

    show_question()


# ------------------------------------------------
# Show current question
# ------------------------------------------------
def show_question():

    global current_question

    if current_question < len(questions):

        question = questions[current_question]

        # Tuple indexes:
        # 0 qno
        # 1 question
        # 2 option1
        # 3 option2
        # 4 option3
        # 5 option4
        # 6 answer

        question_label.config(
            text=str(current_question + 1) + ". " + str(question[1])
        )

        option1.config(
            text=question[2],
            value=question[2]
        )

        option2.config(
            text=question[3],
            value=question[3]
        )

        option3.config(
            text=question[4],
            value=question[4]
        )

        option4.config(
            text=question[5],
            value=question[5]
        )

        answer_var.set("")


# ------------------------------------------------
# Check current answer and go to next question
# ------------------------------------------------
def next_question():

    global current_question
    global score

    if len(questions) == 0:

        messagebox.showwarning(
            "Start Test",
            "Please start a test first"
        )

        return

    selected_answer = answer_var.get()

    if selected_answer == "":

        messagebox.showwarning(
            "Select Answer",
            "Please select an option"
        )

        return

    question = questions[current_question]

    correct_answer = str(question[6])

    if selected_answer == correct_answer:

        score = score + 1

    current_question = current_question + 1

    if current_question < len(questions):

        show_question()

    else:

        messagebox.showinfo(
            "Test Completed",
            "Roll No: " + str(rollno) +
            "\nScore: " + str(score) +
            "/" + str(len(questions))
        )

        current_question = 0
        questions.clear()

        question_label.config(
            text="Test Completed"
        )

        answer_var.set("")


# ------------------------------------------------
# Back to Student page
# ------------------------------------------------
def back():

    root.destroy()

    os.system(
        'python student.py "' + str(rollno) + '"'
    )


# ------------------------------------------------
# GUI
# ------------------------------------------------
tk.Label(
    root,
    text="ONLINE TEST",
    font=("Arial", 22)
).pack(pady=20)


tk.Label(
    root,
    text="Student Roll No: " + str(rollno)
).pack(pady=5)


tk.Label(
    root,
    text="Select Subject"
).pack(pady=5)


subject_combo = ttk.Combobox(
    root,
    textvariable=subject_var,
    width=30
)

subject_combo["values"] = (
    "Reasoning",
    "Aptitude",
    "English",
    "GK"
)

subject_combo.pack(pady=5)


tk.Button(
    root,
    text="START TEST",
    command=start_test
).pack(pady=15)


question_label = tk.Label(
    root,
    text="Select a subject and click START TEST",
    font=("Arial", 14),
    wraplength=700
)

question_label.pack(pady=25)


option1 = tk.Radiobutton(
    root,
    variable=answer_var
)

option1.pack(anchor="w", padx=120, pady=5)


option2 = tk.Radiobutton(
    root,
    variable=answer_var
)

option2.pack(anchor="w", padx=120, pady=5)


option3 = tk.Radiobutton(
    root,
    variable=answer_var
)

option3.pack(anchor="w", padx=120, pady=5)


option4 = tk.Radiobutton(
    root,
    variable=answer_var
)

option4.pack(anchor="w", padx=120, pady=5)


tk.Button(
    root,
    text="NEXT",
    width=15,
    command=next_question
).pack(pady=20)


tk.Button(
    root,
    text="Back",
    width=15,
    command=back
).pack(pady=10)


root.mainloop()
