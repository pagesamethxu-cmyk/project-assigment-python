import json

FILE_NAME = "students.json"
students = []

def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data():
    with open(FILE_NAME, "w") as f:
        json.dump(students, f, indent=4)

def add_student(student):
    students.append(student)
