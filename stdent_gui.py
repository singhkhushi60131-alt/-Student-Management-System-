import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
roll_no INTEGER PRIMARY KEY,
name TEXT,
age INTEGER,
course TEXT
)
""")
conn.commit()

root = tk.Tk()
root.title("Student Management System")
root.geometry("500x450")
root.configure(bg="lightblue")

tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold"),
    bg="lightblue"
).pack(pady=20)

tk.Label(root, text="Roll Number").pack()
roll = tk.Entry(root)
roll.pack()

tk.Label(root, text="Student Name").pack()
name = tk.Entry(root)
name.pack()

tk.Label(root, text="Age").pack()
age = tk.Entry(root)
age.pack()

tk.Label(root, text="Course").pack()
course = tk.Entry(root)
course.pack()

def add_student():
    try:
        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?)",
            (int(roll.get()), name.get(),
             int(age.get()), course.get())
        )
        conn.commit()
        messagebox.showinfo("Success", "Student Added!")
    except (ValueError, sqlite3.IntegrityError):
        messagebox.showerror("Error", "Check your details!")

def display_student():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    result = ""
    for s in records:
        result += str(s) + "\n"

    messagebox.showinfo("Student Records", result or "No records found")

tk.Button(root, text="Add Student",
          command=add_student).pack(pady=10)

tk.Button(root, text="Display Students",
          command=display_student).pack(pady=5)

root.mainloop()