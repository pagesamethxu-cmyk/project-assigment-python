import studentmanagement as sm
from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)
  
# load data first
sm.students = sm.load_data()

while True:
    print("\n--- Student Management ---")
    print("1. Add")
    print("2. View")
    print("3. Search")
    print("4. Update")
    print("5. Delete")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print('Good luck!')
        break
