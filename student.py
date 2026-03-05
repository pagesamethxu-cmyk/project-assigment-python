import studentmanagement as sm


def add_student():
    while True:
        name = input("Enter Student Name: ")
        if name == "":
            print("Please enter name again.")
        elif not name.replace(" ","").isalpha():
            print("Please enter letters only.")
        else:
            break

    while True:
        id = input("Enter Student ID: ").strip()
        if not id.isdigit():
            print("Please enter number again.")
            continue
        if any(s["id"] == id for s in sm.students):
            print("ID already exists.")
        else:
            break

    while True:
        value = input("Enter Student Class: ").strip()
        if value.isdigit() and int(value) <= 12:
            number = int(value)
            break
        else:
            print("Class must be 12 or below.")

    while True:
        gender = input("Enter Gender (M/F): ").strip().upper()
        if gender in ['M', 'F']:
            break
        else:
            print("Enter M or F only.")

    while True:
        try:
            age = int(input("Enter Age: "))
            if age > 6:
                break
            else:
                print("Age must be greater than 6.")
        except ValueError:
            print("Invalid age.")

    sm.add_student({
        "name": name,
        "id": id,
        "class": number,
        "gender": gender,
        "age": age
    })

    sm.save_data()
    print("Student added!")


def view_students():
    if not sm.students:
        print("No students.")
        return

    for s in sm.students:
        print(f"ID: {s['id']}, Name: {s['name']}, Class: {s['class']}, Age: {s['age']}")


def search_student():
    key = input("Enter ID or Name: ")
    for s in sm.students:
        if s["id"] == key or s["name"] == key:
            print(f"ID: {s['id']}, Name: {s['name']}, Age: {s['age']}")
            return
    print("Student not found.")


def update_student():
    key = input("Enter ID to update: ")
    for s in sm.students:
        if s["id"] == key:
            new_name = input("New name: ")
            if new_name:
                s["name"] = new_name
            sm.save_data()
            print("Updated!")
            return
    print("Student not found.")


def delete_student():
    key = input("Enter ID to delete: ")
    for s in sm.students:
        if s["id"] == key:
            sm.students.remove(s)
            sm.save_data()
            print("Deleted!")
            return
    print("Student not found.")
