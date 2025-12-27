import tkinter as tk
from tkinter import messagebox
import main   # your logic file


# ---------- BUTTON FUNCTIONS ----------
def add_student_ui():
    sid = entry_id.get()
    name = entry_name.get()
    marks = entry_marks.get()

    if not sid or not name or not marks:
        messagebox.showerror("Error", "All fields required")
        return

    try:
        marks = int(marks)
    except ValueError:
        messagebox.showerror("Error", "Marks must be a number")
        return

    main.add_student(sid, name, marks)
    messagebox.showinfo("Success", "Student added")

    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_marks.delete(0, tk.END)


def view_students_ui():
    students = main.get_all_students()
    if not students:
        messagebox.showinfo("Students", "No students found")
        return

    text = ""
    for s in students:
        text += f"ID: {s[0]}, Name: {s[1]}, Marks: {s[2]}, Grade: {s[3]}\n"

    messagebox.showinfo("Students List", text)


# ---------- TKINTER WINDOW ----------
root = tk.Tk()
root.title("Student Management System")
root.geometry("400x350")

tk.Label(root, text="Student Management System", font=("Arial", 14)).pack(pady=10)

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Student Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Marks").pack()
entry_marks = tk.Entry(root)
entry_marks.pack()

tk.Button(root, text="Add Student", command=add_student_ui).pack(pady=5)
tk.Button(root, text="View Students", command=view_students_ui).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()

