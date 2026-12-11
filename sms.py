import csv
import os

FILE_NAME = "students.csv"
HEADERS = ["ID", "Name", "Age", "Course", "Phone"]


def init_file():

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            csv.writer(f).writerow(HEADERS)


def read_all():

    with open(FILE_NAME, "r", newline="") as f:
        rows = list(csv.reader(f))
    return rows[1:]


def write_all(rows):

    try:
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
            writer.writerows(rows)
        return True
    except PermissionError:
        print("Cannot save! Close 'students.csv' in Excel and try again.")
        return False


def find_index(rows, student_id):
    for i, row in enumerate(rows):
        if row[0] == student_id:
            return i
    return None


def add():
    rows = read_all()

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("ID cannot be empty.")
        return
    if find_index(rows, student_id) is not None:
        print("A student with this ID already exists.")
        return

    name = input("Enter name: ").strip()
    age = input("Enter age: ").strip()
    if not age.isdigit():
        print("Age must be a number.")
        return
    course = input("Enter course: ").strip()
    phone = input("Enter phone number: ").strip()

    rows.append([student_id, name, age, course, phone])
    if write_all(rows):
        print("Student added successfully!")


def view():
    rows = read_all()
    if not rows:
        print("No students found.")
        return

    print("Opening Excel sheet...")
    try:
        os.startfile(FILE_NAME)
    except AttributeError:
        print("This feature works only on Windows.")
    except OSError:
        print("Could not open the file. Please open 'students.csv' manually.")


def update():
    rows = read_all()
    student_id = input("Enter ID of the student to update: ").strip()
    i = find_index(rows, student_id)
    if i is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    labels = ["Name", "Age", "Course", "Phone"]
    for col, label in enumerate(labels, start=1):
        new_value = input(f"{label} [{rows[i][col]}]: ").strip()
        if new_value:
            if label == "Age" and not new_value.isdigit():
                print("Age must be a number. Skipped.")
                continue
            rows[i][col] = new_value

    if write_all(rows):
        print("Student updated successfully!")


def delete():
    rows = read_all()
    student_id = input("Enter ID of the student to delete: ").strip()
    i = find_index(rows, student_id)
    if i is None:
        print("Student not found.")
        return

    confirm = input(f"Delete '{rows[i][1]}'? (y/n): ").strip().lower()
    if confirm == "y":
        rows.pop(i)
        if write_all(rows):
            print("Student deleted successfully!")
    else:
        print("Delete cancelled.")


def menu():
    while True:
        print("\n=====WELCOME TO SMS=====")
        print("1. Add new student")
        print("2. Update student")
        print("3. View students")
        print("4. Delete student")
        print("5. Exit")

        try:
            ch = int(input("Enter your choice (1 to 5): "))
        except ValueError:
            print("Please enter a number between 1 and 5.")
            continue

        if ch == 1:
            add()
        elif ch == 2:
            update()
        elif ch == 3:
            view()
        elif ch == 4:
            delete()
        elif ch == 5:
            print("Thank you...")
            break
        else:
            print("Enter a valid choice.")


init_file()
menu()
