def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    elif marks >= 60:
        return 'C'
    else:
        return "Fail"


def add_student(student_id, name, marks):
    grade = calculate_grade(marks)
    with open("students.txt", "a") as file:
        file.write(f"{student_id},{name},{marks},{grade}\n")


def get_all_students():
    students = []
    try:
        with open("students.txt", "r") as file:
            for line in file:
                students.append(tuple(line.strip().split(",")))
    except FileNotFoundError:
        pass
    return students
